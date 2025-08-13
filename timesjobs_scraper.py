import time
import requests
from bs4 import BeautifulSoup
print ('put some unwanted skills here:')
unwanted_skills = input('>')
print(f'filtering out {unwanted_skills} ')

def get_jobs():
    html_content = requests.get("https://www.timesjobs.com/candidate/job-search.html?searchType=personalizedSearch&from=submit&searchTextSrc=&searchTextText=&txtKeywords=python&txtLocation=").text
    content = BeautifulSoup(html_content,'lxml')
    blocks = content.find_all('li',class_ ="clearfix job-bx wht-shd-bx")
    for index,block in enumerate(blocks):
        posted_on = block.find('span',class_="sim-posted").text.strip()
        
        if 'few' in posted_on.lower():
            job = block.find('h2',class_="heading-trun")
            job_title = job['title'].strip()
            company_name= block.find('h3',class_="joblist-comp-name").text.strip()
            skills = block.find('div',class_ ='more-skills-sections' ).text.strip()
            apply_link = block.find('a',class_='posoverlay_srp')['href']
            skills_list = [skill.strip() for skill in skills.split('\n') if skill.strip()]
            if unwanted_skills.lower() not in skills.lower():
                with open(rf"C:\Users\anes benrahmoune\Desktop\jobs\{index}.txt",'w')as f:
                    f.write(f'job title : {job_title}\n')
                    f.write(f'company name : {company_name}\n')
                    f.write(f'skills :\n')
                    for skill in skills_list:
                        f.write(f'- {skill}\n')
                    f.write(f'posted on : {posted_on}\n')
                    f.write(f'apply link : {apply_link}\n')
                print(f'{index} file created successfully')

if __name__ == '__main__':
    while True:
        get_jobs()
        sleep_time = 60
        print ('refreshing in 10 min')
        time.sleep(sleep_time*10)
