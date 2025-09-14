import selenium.common
from selenium import webdriver
from selenium.webdriver.common.by import By
import os
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

PROMISED_DOWN = 200
PROMISED_UP = 200
USERNAME = ""
PASSWORD =""



class InternetSpeedTwitterBot:
    def __init__(self):
        user_data_dir = os.path.join(os.getcwd(), "chrome_profile")
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach", True)
        chrome_options.add_argument(f"--user-data-dir={user_data_dir}")
        self.driver = webdriver.Chrome(options= chrome_options)

        self.wait = WebDriverWait(self.driver, 2)
        self.up = None
        self.down = None
        self.go_button = None

    def get_internet_speed(self):
        self.driver.get(url= "https://www.speedtest.net/")

        go_button = self.wait.until(ec.presence_of_element_located((By.CLASS_NAME, "start-text")))
        go_button.click()
        # up_element = self.driver.find_element(By.XPATH,
        #                                    '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]'
        #                                    '/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[2]/div/div[2]/span')
        # down_element = self.driver.find_element(By.XPATH,
        #                                      '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]'
        #                                      '/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[1]/div/div[2]/span')
        down_element = self.driver.find_element(By.CSS_SELECTOR,
                                                "span[class^= 'result-data-large number result-data-value download-speed']")
        up_element = self.driver.find_element(By.CSS_SELECTOR,
                                              "span[class^= 'result-data-large number result-data-value upload-speed']")

        long_wait = WebDriverWait(self.driver, 75)
        long_wait.until(ec.text_to_be_present_in_element((By.CSS_SELECTOR,
                                                          "span[class^= 'result-data-large number result-data-value upload-speed']"),
                                                         "."))
        self.up = up_element.text
        self.down = down_element.text
        print(self.up, self.down)



    def tweet_at_provider(self):
        self.driver.get(url="https://x.com/")

        wait = WebDriverWait(self.driver, 10)
        try:
            wait.until(ec.presence_of_element_located((By.XPATH, "//span[contains(text(),'Sign in')]")))

            sign_in_button = wait.until(ec.presence_of_element_located((By.XPATH, "//span[contains(text(),'Sign in')]")))
            sign_in_button.click()

            user_input = wait.until(ec.element_to_be_clickable((By.TAG_NAME,"input")))
            user_input.send_keys(USERNAME)

            next_button = self.driver.find_element(By.XPATH, "//span[contains(text(),'Next')]")
            next_button.click()

            password_input = wait.until(ec.presence_of_element_located((By.NAME, "password")))
            password_input.send_keys(PASSWORD)

            login_button = wait.until(ec.visibility_of_element_located((By.XPATH, "//span[contains(text(),'Log in')]")))
            login_button.click()

            tweet_text = wait.until(ec.visibility_of_element_located((By.CSS_SELECTOR,
                                                                      "div.public-DraftEditor-content[contenteditable='true']")))
            tweet_text.send_keys(
                f"Hey ISP, why is my speed {self.down}/{self.up} when it should be {PROMISED_DOWN}/{PROMISED_UP}")

        except selenium.common.TimeoutException:
            tweet_text = wait.until(ec.visibility_of_element_located((By.CSS_SELECTOR,
                                                                      "div.public-DraftEditor-content[contenteditable='true']")))
            tweet_text.send_keys(f"Hey ISP, good job on getting me {self.down}down/{self.up}up when it should be {PROMISED_DOWN}down/{PROMISED_UP}down")

        post_button = tweet_text.find_element(By.XPATH, "//span[contains(text(),'Post')]")
        post_button.click()

bot = InternetSpeedTwitterBot()
bot.get_internet_speed()
bot.tweet_at_provider()