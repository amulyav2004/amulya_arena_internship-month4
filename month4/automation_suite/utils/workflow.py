import json
from utils.logger import logger
from file_organizer.organizer import FileOrganizer
from web_scraper.scraper import NewsScraper
from email_automation.sender import EmailSender
from system_monitor.monitor import SystemMonitor
from config import config

class WorkflowDesigner:
    def __init__(self):
        self.modules = {
            "file_organizer": FileOrganizer(
                config.get("file_organizer.organized_path"),
                config.get("file_organizer.categories")
            ),
            "web_scraper": NewsScraper(),
            "email_sender": EmailSender(config),
            "system_monitor": SystemMonitor()
        }

    def run_workflow(self, workflow_json):
        """Execute a sequence of tasks defined in JSON"""
        try:
            workflow = json.loads(workflow_json)
            logger.info(f"Starting workflow: {workflow.get('name', 'Unnamed')}")
            
            for step in workflow.get('steps', []):
                module_name = step.get('module')
                action = step.get('action')
                params = step.get('params', {})
                
                logger.info(f"Executing Step: {module_name}.{action}")
                self._execute_step(module_name, action, params)
                
            logger.info("Workflow completed successfully.")
        except Exception as e:
            logger.error(f"Workflow failed: {e}")

    def _execute_step(self, module_name, action, params):
        module = self.modules.get(module_name)
        if not module:
            raise ValueError(f"Module {module_name} not found.")

        method = getattr(module, action, None)
        if not method:
            raise ValueError(f"Action {action} not found in {module_name}.")

        return method(**params)
