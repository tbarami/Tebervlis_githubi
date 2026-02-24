from selenium import webdriver
from selenium.webdriver.common.by import By
import time

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

credentials = [
    ("both@gmail.com","123"),# dalogindeba
    ("both@gmail.com", "12345"), #ar dalogindeba
    ("both@gmail.com", " "),#ar dalogindeba
    ("both@gmail.com", ""),#ar dalogindeba
    ("araboth@gmail.com", "123"),  # ar dalogindeba
    ("araboth@gmail.com", "12345"),  # ar dalogindeba
    ("araboth@gmail.com", " "), #ar dalogindeba
    ("araboth@gmail.com", ""), #ar dalogindeba
    (" ", "123"),  # ar dalogindeba
    (" ", "12345"),  # ar dalogindeba
    (" ", " "),  # ar dalogindeba
    (" ", ""),  # ar dalogindeba
    ("", "123"),  # ar dalogindeba
    ("", "12345"),  # ar dalogindeba
    ("", " "),  # ar dalogindeba
    ("", ""),  # ar dalogindeba
]
for username,password in credentials:
    time.sleep(2)
    driver = webdriver.Chrome()
    driver.get('https://e-school.ge')
    driver.maximize_window()
    driver.find_element(By.ID, 'urname').send_keys(username)
    driver.find_element(By.XPATH,'//input[@type="password"]').send_keys(password)
    driver.find_element(By.CSS_SELECTOR,'input[value="ავტორიზაცია"]').click()
    #driver.find_element(By.NAME,'choose_admin').click()

    try:
        WebDriverWait(driver,2).until(EC.alert_is_present())
        driver.switch_to.alert.accept()
        WebDriverWait(driver,2).until(EC.title_is("E-School Login"))
        print(driver.title)
    except:
        WebDriverWait(driver, 2).until(EC.title_is("E-School"))
        print(driver.title)
    driver.quit()



def rame_punqcia(username,password):
    wait = WebDriverWait(driver, 2)
    driver.find_element(By.ID, 'urname').send_keys(username)
    driver.find_element(By.XPATH,'//input[@type="password"]').send_keys(password)
    driver.find_element(By.CSS_SELECTOR,'input[value="ავტორიზაცია"]').click()
    #

    try:
        wait.until(EC.alert_is_present())
        driver.switch_to.alert.accept()
        wait.until(EC.title_is("E-School Login"))
        print(driver.title)
    except:
        wait.until(EC.presence_of_element_located((By.NAME, 'choose_admin')))
        driver.find_element(By.NAME, 'choose_admin').click()
        wait.until(EC.title_is("E-School"))
        print(driver.title)
        driver.get('https://e-school.ge?logout=1')


driver = webdriver.Chrome()
driver.get('https://e-school.ge')
driver.maximize_window()
for username,password in credentials:
    rame_punqcia(username,password)
driver.quit()







