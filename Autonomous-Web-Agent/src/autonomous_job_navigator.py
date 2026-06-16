import argparse
import asyncio
import json
import os
try:
    from dotenv import load_dotenv
    HAS_DOTENV = True
except ImportError:
    HAS_DOTENV = False

try:
    from browser_use import Agent, Browser, ChatOpenAI, Tools
    from browser_use.tools.views import UploadFileAction
    HAS_BROWSER_USE = True
except ImportError:
    HAS_BROWSER_USE = False

def manual_load_dotenv(path=".env"):
    if os.path.exists(path):
        with open(path, "r") as f:
            for line in f:
                if "=" in line and not line.startswith("#"):
                    key, val = line.strip().split("=", 1)
                    os.environ[key] = val.strip("'").strip('"')

if HAS_DOTENV:
    load_dotenv()
else:
    manual_load_dotenv()

class WebTaskNavigator:
    def __init__(self, model_id: str = "gpt-4o"):
        self.llm = ChatOpenAI(model=model_id)
        self.browser = Browser(cross_origin_iframes=True)
        self.tools = Tools()

    @staticmethod
    def _create_upload_tool(tools_instance, file_path):
        """Registers a custom file upload action for the agent."""
        @tools_instance.action(description=f'Upload local file: {os.path.basename(file_path)}')
        async def upload_attachment(browser_session):
            return UploadFileAction(path=file_path, index=0)
        return tools_instance

    async def execute_form_automation(self, profile_data: dict, target_url: str, attachment_path: str = None):
        """
        Orchestrates an autonomous agent to navigate a URL and submit a form based on profile data.
        """
        if attachment_path:
            self._create_upload_tool(self.tools, attachment_path)

        # Dynamic task instruction generation
        task_instruction = f"""
        - Goal: Navigate to {target_url} and professionally complete the submission form.
        - Source Data: Use the provided JSON profile as the absolute source of truth: {json.dumps(profile_data)}
        - Process:
            1. Scrape the page to identify all required fields (Input, Dropdowns, Uploads).
            2. Match profile data to the corresponding UI elements.
            3. Handle any modal popups or secondary navigation steps.
            4. If an upload is required, use the registered 'upload_attachment' action.
            5. Finalize the task by clicking the primary submission button.
            6. Verify submission success through page content analysis.
        - Constraint: Proceed step-by-step, verifying each action before moving to the next.
        """

        agent = Agent(
            task=task_instruction,
            llm=self.llm,
            browser=self.browser,
            tools=self.tools,
            available_file_paths=[attachment_path] if attachment_path else []
        )

        print(f"[INFO] Starting Autonomous Navigator for: {target_url}")
        history = await agent.run()
        return history.final_result()

async def main():
    parser = argparse.ArgumentParser(description='Autonomous Web Task Navigator')
    parser.add_argument('--config', default='configs/demo_profile.json', help='Path to user profile JSON')
    parser.add_argument('--url', required=True, help='Target URL for automation')
    parser.add_argument('--file', help='Optional file to upload (e.g. Resume/ID)')
    
    args = parser.parse_args()

    # Load Demo Profile
    if not os.path.exists(args.config):
        print(f"[WARNING] Config not found at {args.config}. Using internal mock data.")
        profile = {
            "full_name": "Alex Rivier",
            "contact_email": "alex.rivier@example.com",
            "location": "San Francisco, CA",
            "specialization": "Full-Stack Development"
        }
    else:
        with open(args.config, 'r') as f:
            profile = json.load(f)

    navigator = WebTaskNavigator()
    try:
        final_status = await navigator.execute_form_automation(
            profile_data=profile,
            target_url=args.url,
            attachment_path=args.file
        )
        print("\n[SUCCESS] Automation Cycle Complete:")
        print(final_status)
    except Exception as e:
        print(f"[ERROR] Automation Failed: {e}")

if __name__ == "__main__":
    asyncio.run(main())
