from botcity.core import DesktopBot
# Uncomment the line below for integrations with BotMaestro
# Using the Maestro SDK
# from botcity.maestro import *


class Bot(DesktopBot):
    def action(self, execution=None):
        # Uncomment to silence Maestro errors when disconnected
        # if self.maestro:
        #     self.maestro.RAISE_NOT_CONNECTED = False

        # Fetch the Activity ID from the task:
        # task = self.maestro.get_task(execution.task_id)
        # activity_id = task.activity_id

        # Opens the BotCity website.
        self.browse("http://www.youtube.com")
        # self.execute(r'C:\Users\Kauã\Desktop\Programas\MSI Afterburner.lnk') # abrir pelo executavel ou atalho
        
        # Searching for element 'pesquisar '
        if not self.find("pesquisar", matching=0.97, waiting_time=10000):
            self.not_found("pesquisar")
        self.click()
        self.paste("die for you")
        self.enter()
        
        
        # Searching for element 'video '
        while not self.find("video", matching=0.97, waiting_time=1000):
            self.not_found("video")
            while not self.find("video", matching=0.97, waiting_time=10):
                self.scroll_down(clicks=3)
        self.click()
        
        # Searching for element 'pularanuncio '
        if not self.find("pular anuncio", matching=0.97, waiting_time=10000):
            self.not_found("pular anuncio")
        self.click()
        
        
        # Uncomment to mark this task as finished on BotMaestro
        # self.maestro.finish_task(
        #     task_id=execution.task_id,
        #     status=AutomationTaskFinishStatus.SUCCESS,
        #     message="Task Finished OK.",
        #     total_items=0,
        #     processed_items=0,
        #     failed_items=0
        # )

    def not_found(self, label):
        print(f"Element not found: {label}")


if __name__ == '__main__':
    Bot.main()



