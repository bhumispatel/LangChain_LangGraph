# Stuff: Simply "stuff" all your documents into a single prompt. This is the simplest approach (see here for more on the create_stuff_documents_chain constructor, which is used for this method).
# Map-reduce: Summarize each document on its own in a "map" step and then "reduce" the summaries into a final summary (see here for more on the MapReduceDocumentsChain, which is used for this method).

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import MapReduceDocumentsChain, ReduceDocumentsChain
from langchain.chains.llm import LLMChain
from langchain_community.document_loaders import WebBaseLoader
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from langchain.text_splitter import CharacterTextSplitter

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

model = ChatOpenAI(
    model="gpt-4o-mini",  # or "gpt-4", "gpt-3.5-turbo", etc.
    api_key=api_key,
)

loader = WebBaseLoader("https://www.tutorialsteacher.com/linq/linq-api")
docs = loader.load()

# Define prompt
prompt = ChatPromptTemplate.from_messages(
    [("system", "Write a concise summary of the following:\\n\\n{context}")]
)

# Instantiate chain
chain = create_stuff_documents_chain(model, prompt)

# Invoke chain
result = chain.invoke({"context": docs})
print(result)
##########################################################################################################
# steaming the output
# for token in chain.stream({"context": docs}):
#     print(token, end="|")
##########################################################################################################
# Map-Reduce approach
# Split documents into smaller chunks if needed
text_splitter = CharacterTextSplitter.from_tiktoken_encoder(
    chunk_size=1000, chunk_overlap=0
)
split_docs = text_splitter.split_documents(docs)

# Map prompt - summarize each chunk
map_template = """Write a concise summary of the following:
{docs}
CONCISE SUMMARY:"""
map_prompt = PromptTemplate.from_template(map_template)
map_chain = LLMChain(llm=model, prompt=map_prompt)

# Reduce prompt - combine summaries
reduce_template = """The following is a set of summaries:
{docs}
Take these and distill it into a final, consolidated summary.
FINAL SUMMARY:"""
reduce_prompt = PromptTemplate.from_template(reduce_template)
reduce_chain = LLMChain(llm=model, prompt=reduce_prompt)

# Combine documents chain for reducing
combine_documents_chain = create_stuff_documents_chain(model, reduce_prompt)

# Create the reduce chain
reduce_documents_chain = ReduceDocumentsChain(
    combine_documents_chain=combine_documents_chain,
    collapse_documents_chain=combine_documents_chain,
    token_max=4000,
)

# Create map-reduce chain
map_reduce_chain = MapReduceDocumentsChain(
    llm_chain=map_chain,
    reduce_documents_chain=reduce_documents_chain,
    document_variable_name="docs",
    return_intermediate_steps=False,
)

# Run the map-reduce chain
result = map_reduce_chain.run(split_docs)
print("Map-Reduce Result:")
print(result)
