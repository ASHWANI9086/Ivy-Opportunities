# opportunities/auto_apply.py
from selenium import webdriver
from selenium.webdriver.common.by import By

def auto_apply(opportunity_link, resume_path, user_info):
    driver = webdriver.Chrome()
    driver.get(opportunity_link)
    
    # Example: Fill form fields
    driver.find_element(By.NAME, "name").send_keys(user_info['name'])
    driver.find_element(By.NAME, "email").send_keys(user_info['email'])
    
    # Upload resume
    driver.find_element(By.NAME, "resume").send_keys(resume_path)
    
    driver.find_element(By.ID, "submit").click()
    driver.quit()