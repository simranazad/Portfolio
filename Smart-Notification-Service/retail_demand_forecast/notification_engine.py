import smtplib
from email.message import EmailMessage
import ssl
import os
import re
import base64
import json
from datetime import datetime
from openai import OpenAI
from dotenv import load_dotenv

# Load configuration from .env
load_dotenv()

# Initialize AI Client
ai_client = OpenAI(api_key=os.getenv("AI_SERVICE_API_KEY"))

class NotificationEngine:
    def __init__(self):
        self.smtp_host = os.getenv("SMTP_HOST", "smtp.your-service.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", "587"))
        self.smtp_user = os.getenv("SMTP_USER")
        self.smtp_pass = os.getenv("SMTP_PASSWORD")
        self.sender_email = os.getenv("SENDER_EMAIL", "reports@your-service.com")

    def send_report_email(self, subject, html_content, recipients, cc=None):
        """Dispatches an HTML report via SMTP."""
        try:
            msg = EmailMessage()
            msg["Subject"] = subject
            msg["From"] = self.sender_email
            msg["To"] = ", ".join(recipients) if isinstance(recipients, list) else recipients
            if cc:
                msg["Cc"] = ", ".join(cc) if isinstance(cc, list) else cc
            
            msg.set_content(html_content, subtype='html')
            
            context = ssl.create_default_context()
            with smtplib.SMTP(self.smtp_host, self.smtp_port) as server:
                server.starttls(context=context)
                if self.smtp_user and self.smtp_pass:
                    server.login(self.smtp_user, self.smtp_pass)
                server.send_message(msg)
            
            print(f"v Notification dispatched to {recipients}")
            return True
        except Exception as e:
            print(f"⚠ Dispatch Failed: {e}")
            return False

def extract_visual_metrics(image_path: str):
    """
    Uses Vision AI to extract operational metrics from a dashboard snapshot.
    """
    try:
        with open(image_path, "rb") as img:
            b64_img = base64.b64encode(img.read()).decode('utf-8')
        
        prompt = """
        Analyze the provided operational dashboard and extract the following metrics:
        1. Completed Tasks (Label: 'Cancelled' or 'Done')
        2. Items in Progress (Label: 'Draft' or 'WIP')
        3. Scheduled Units (Label: 'Scheduled')
        4. Pending Backlog (Label: 'Backlog' or 'To Be Planned')
        
        Return a JSON object with keys: completed, in_progress, scheduled, backlog.
        If a metric is missing, use 0.
        """
        
        response = ai_client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64_img}"}}
                ]
            }]
        )
        
        raw_content = response.choices[0].message.content
        # Extract JSON block
        json_match = re.search(r'\{.*\}', raw_content, re.DOTALL)
        if json_match:
            return json.loads(json_match.group(0))
        return None
    except Exception as e:
        print(f"⚠ Vision Extraction Error: {e}")
        return None

def generate_performance_comparison(current_img, previous_img):
    """
    Analyzes two snapshots and identifies trends.
    """
    current_metrics = extract_visual_metrics(current_img)
    previous_metrics = extract_visual_metrics(previous_img)
    
    if not current_metrics or not previous_metrics:
        return None
    
    trends = {}
    for key in current_metrics:
        trends[key] = {
            "current": current_metrics[key],
            "previous": previous_metrics[key],
            "change": current_metrics[key] - previous_metrics[key]
        }
    
    return trends

def build_report_html(trends, title="Operational Efficiency Report"):
    """
    Converts trend data into a professional HTML email template.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    table_rows = ""
    for metric, data in trends.items():
        change_color = "green" if data['change'] >= 0 else "red"
        table_rows += f"""
            <tr>
                <td style='padding: 10px; border-bottom: 1px solid #eee;'>{metric.capitalize()}</td>
                <td style='padding: 10px; border-bottom: 1px solid #eee; text-align: center;'>{data['previous']}</td>
                <td style='padding: 10px; border-bottom: 1px solid #eee; text-align: center;'>{data['current']}</td>
                <td style='padding: 10px; border-bottom: 1px solid #eee; text-align: center; color: {change_color};'>
                    {"+" if data['change'] > 0 else ""}{data['change']}
                </td>
            </tr>
        """
    
    html = f"""
    <html>
        <body style='font-family: Arial, sans-serif; color: #333;'>
            <h2 style='color: #2c3e50;'>{title}</h2>
            <p>Generated on: {timestamp}</p>
            <table style='width: 100%; border-collapse: collapse;'>
                <tr style='background-color: #f8f9fa;'>
                    <th style='padding: 10px; text-align: left;'>Metric</th>
                    <th style='padding: 10px;'>Previous</th>
                    <th style='padding: 10px;'>Current</th>
                    <th style='padding: 10px;'>Delta</th>
                </tr>
                {table_rows}
            </table>
            <p style='margin-top: 20px; font-size: 0.9em; color: #7f8c8d;'>
                This is an automated intelligence report generated by the Vision-AI Notification Engine.
            </p>
        </body>
    </html>
    """
    return html

if __name__ == "__main__":
    # Mock Example for Portfolio Demonstration
    curr = "ops_snapshot_v2.png"
    prev = "ops_snapshot_v1.png"
    
    if os.path.exists(curr) and os.path.exists(prev):
        efficiency_trends = generate_performance_comparison(curr, prev)
        if efficiency_trends:
            report_body = build_report_html(efficiency_trends)
            
            # Send (if configured)
            notifier = NotificationEngine()
            # notifier.send_report_email("Weekly Efficiency Update", report_body, ["manager@example.com"])
            
            print("v Analytics and visualization cycle complete.")
            print("Preview of trends calculated:")
            print(json.dumps(efficiency_trends, indent=2))
        else:
            print("⚠ Trend analysis failed.")
    else:
        print("⚠ Source snapshots not found. Please ensure image assets are in place.")
