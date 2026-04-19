![Selenium mcp logo](/images/selenium-mcp-logo-lm.png#gh-light-mode-only) 
![Selenium mcp logo](/images/selenium-mcp-logo-dm.png#gh-dark-mode-only)


![Static Badge](https://img.shields.io/badge/python-3.10-yellow)
![Static Badge](https://img.shields.io/badge/fastmcp-3.1.1-teal)
![Static Badge](https://img.shields.io/badge/selenium-4.41.0-darkgreen)
![Static Badge](https://img.shields.io/badge/google-gemini-blue)


# Introduction
This server is implemented in python to bridge the gap between the AI Assistant or (custom MCP clients) and Selenium Webdrivers. It exposes selenium webdriver functionalities as MCP tools allowing AI assistanct/MCP clients to user them to perform task for web automation, web testing or web scraping.

## Release Notes

### Version 3.0.0 - Release 19 April 2026
In this version, we have added new tools to get the list of urls from the webpage.
1. Seperated MCP client and MCP server. Go to [dev setup](#dev-setup) for more detail.
2. Added static token verification for MCP client and MCP server. 
3. **Bug Fix**: Added handeing for in the get_list_of_urls tool for None, False, 0, empty strings ""
### Version 2.0.1 - Release 11 April 2026
In this version, minor enhancements are made in error code, return types and readme file
1. Retun type changes from Union[None, dict], int, bool to str in 
    1. cookies.py
    2. find.py
    3. get.py
    4. input.py
### Version 2.0.0 - Release 4 April 2026
In this version, we have done some structural changes like seperating functions into save and get. Now save is just focused on saving files on the disk. And get is where LLM wants to get the data from the browser. 

Following are the list of enhancements:
1. Get: To get webpage as markdown, html, screenshot, element's screenshot, list of urls
2. JS Executor: To execute javascript code for interacting with the webpage
3. Files: To upload and download files
4. Alerts: To handle alerts
5. Click: Added drag and drop of elements by xpath
6. File: To save webpage as pdf on disk

### Version 1.0.0 - Release 31 March 2026
1. Web Driver: Create new or quit exiting webdiver sessions
2. Cookies: To manage cookies (add, delete, get, clear)
3. Clicks: To perform clicks on elements (left client, right click, double click)
4. Browser: To navigate urls and manage browser capabilities like resize, maximize, minimize, fullscreen, etc.
5. Scroll: To scroll the entire webpage
6. Input: Input text into elements and select/unselect checkbox, radio buttons, dropdowns options, etc.
7. Find: To find element by xPaths

## Key Features
1. Humanised error handleing, enables LLM to intreperate errors and reconfigure tool usage accordingly
2. Comprehensive element interaction: Clicks, input, select are performed by checking if element is visible, enabled, clickable, etc
3. Full Navigation control: Open New url, click forward, backward, refresh, etc

The tools leverages following technologies to support
1. FastMCP: For MCP server implementation
2. Selenium: For web automation
3. Google GenAI: For AI assistant

### Upcomming
Following are the list of features that will be added in the future:
1. Tools to support Chrome Dev Tools & BiDi
2. Enhance save functionality to save files in different formats
3. Enhanced error handling
4. Multi browser support (Firefox, Edge, Safari, etc)


## Example
Prompt: "Open https://rfpnotification.com and join the waiting list by entering the email address: [test_user@example.com]"

|Before|After|
|------|-----|
|![Before](/images/before.png)|![After](images/after.png)|

After running the script, the browser took the screenshot to check if the email was entered successfully.
![Screenshot](/images/screenshot.png)

### Test In Action
![Test in action](/images/join_waiting_list_testcase.gif)


## Dev Setup
Clone the repository
```
git clone {url}
```

Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies
```bash
pip install -r requirements.txt
```

Create .env file and add AUTH_KEY variable. You can set it to anything ex "hello_world"
```bash
AUTH_KEY={your_auth_key}
```

Run the server
```bash
python server.py
```
Run client
```bash
python client.py
```

# Architecture
The mcp has a very somple architecture as shown below. If this MCP is hosted locally then it communicates via stdio, if it is hosted on cloud then it communicates via http.

![Architecture](/images/architecture.png)


