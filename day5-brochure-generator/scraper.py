from bs4 import BeautifulSoup
import requests

class Website:
    headers= {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/117.0.0.0 Safari/537.36"
        )
    } #To disguise python script as a regular chrome browser so that websites don't block it

    def __init__(self, url):
        #Save the website's URL inside the object so other methods can use it later
        self.url= url
        #Download the raw webpage using our browser-disguised headers
        response=requests.get(url, headers=self.headers)
        #Parse html using BS
        soup= BeautifulSoup(response.content, "html.parser")
        #Grab page title if it exists else 'no title'
        self.title= soup.title.string if soup.title else "Title not found"

        #Get all the url links from the website

        links = [link.get("href") for link in soup.find_all("a")]
        self.links = [link for link in links if link]

        # Get the body section from the website

        if soup.body:
            #Find all non-text tags
            for irrelevant in soup.body(["script", "style", "img", "input"]):
                irrelevant.decompose() #Remove the irrelevant content
            # Once all junk tags are gone, extract clean text separated by newlines and save it
            self.content = soup.body.get_text(separator="\n", strip=True)
        else:
            self.content = ""

    # Join the page title and cleaned body (limit it to how many ever chars)
    def get_contents(self):
        return (self.title + "\n\n" + self.content)[:2_000]
        


























# # Standard headers to fetch a website
# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
# }


# def fetch_website_contents(url):
#     """
#     Return the title and contents of the website at the given url;
#     truncate to 2,000 characters as a sensible limit
#     """
#     response = requests.get(url, headers=headers)
#     soup = BeautifulSoup(response.content, "html.parser")
#     title = soup.title.string if soup.title else "No title found"
#     if soup.body:
#         for irrelevant in soup.body(["script", "style", "img", "input"]):
#             irrelevant.decompose()
#         text = soup.body.get_text(separator="\n", strip=True)
#     else:
#         text = ""
#     return (title + "\n\n" + text)[:2_000]


# def fetch_website_links(url):
#     """
#     Return the links on the webiste at the given url
#     I realize this is inefficient as we're parsing twice! This is to keep the code in the lab simple.
#     Feel free to use a class and optimize it!
#     """
#     response = requests.get(url, headers=headers)
#     soup = BeautifulSoup(response.content, "html.parser")
#     links = [link.get("href") for link in soup.find_all("a")]
#     return [link for link in links if link]
