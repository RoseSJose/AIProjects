from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain.schema import StrOutputParser

import os
os.environ['GOOGLE_API_KEY'] = "**"   # <-- put your Gemini API key here

# Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.6)

def generate_restaurant_name_and_items(cuisine):
    # Step 1: Generate a fancy restaurant name
    prompt_template_name = PromptTemplate(
        input_variables=["cuisine"],
        template="I want to open a restaurant for {cuisine} food. Suggest 1 fancy name in one line. Do not give me more than one name. The Name can be a maximum for 4 words"
    )
    name_chain = prompt_template_name | llm | StrOutputParser()

    # Step 2: Generate menu items
    prompt_template_items = PromptTemplate(
        input_variables=["restaurant_name"],
        template="Suggest some menu items for {restaurant_name}. Only list 5 items. Just the name of the food is enough. Don't give me descriptions of the items. Return it as a list"
    )
    items_chain = prompt_template_items | llm | StrOutputParser()

    # Combine into runnable sequence
    full_chain = {"restaurant_name": name_chain} | items_chain

    # Run
    result = full_chain.invoke({"cuisine": cuisine})

    # Run
    restaurant_name = name_chain.invoke({"cuisine": cuisine})
    menu_items = items_chain.invoke({"restaurant_name": restaurant_name})

    return restaurant_name, menu_items


