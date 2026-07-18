from dotenv import load_dotenv
from openai import OpenAI
from scraper import yc_scrapper

load_dotenv()

openai = OpenAI()


system_prompt = """
You are provided with a list of articles with their text, link, and number of votes as Score.
Display the output in a nicely formatted table.
The table should have the headers listed below:

Headers:
Title
Article Link
Number of votes

Begin your response with 'Here are the 10 most voted articles on YC News website:\n'
"""


def get_user_prompt():
    user_prompt = f"""
Here is a list of articles with their text, link and number of votes for each article.
Based on the number of votes referred to as Score, give me the top 5 most voted articles.
Display the result in tabular form in the terminal.
"""
    articles = yc_scrapper()
    formatted_articles = "\n".join(
        f"Title: {a.get('title', '')}\n"
        f"Link: {a.get('link', '')}\n"
        f"Score: {a.get('upvotes', '')}\n"
        for a in articles
    )

    user_prompt += formatted_articles
    return user_prompt


messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": get_user_prompt()}
]

response = openai.chat.completions.create(
    model='gpt-5-nano',
    messages=messages
)

print(response.choices[0].message.content)
