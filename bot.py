import streamlit as st
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_huggingface import HuggingFaceEmbeddings,ChatHuggingFace,HuggingFaceEndpointEmbeddings,HuggingFaceEndpoint
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()

st.title("PDF Q & A Bot")
st.write("Upload a PDF and ask questions about its content.")

uploaded_file=st.file_uploader("Upload a PDF file", type="pdf")

if uploaded_file:
    with open("data/temp.pdf","wb") as f:
        f.write(uploaded_file.getbuffer())
    
    #load the pdf
    loader=PyPDFLoader("data/temp.pdf")
    documents=loader.load()

    #split the text into chunks
    text_splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=200)
    docs=text_splitter.split_documents(documents)

    #create the embeddings
    embeddings=HuggingFaceEndpointEmbeddings(
            model="sentence-transformers/all-MiniLM-L6-v2",
            task="feature-extraction"
        )

    #store in vector store
    vector_store=FAISS.from_documents(docs,embeddings)

    #create a retriever
    retriever=vector_store.as_retriever(search_type="similarity",search_kwargs={"k":4})


    #create the llm
    llm=HuggingFaceEndpoint(
        # model_name="google/flan-t5-small",
        # task="text2text-generation",
        # temperature=0,
        # max_length=512,
        # top_p=0.95,
        # repetition_penalty=1.15

         repo_id="mistralai/Mistral-7B-Instruct-v0.2",
         task="text-generation"
    )
    model=ChatHuggingFace(llm=llm)
    #creat the prompt

    prompt=PromptTemplate(
        template= """You are a helpful assistant.
            Use the following context to answer the question.
            If you cannot find the answer, say "I don't know."

            Context:
            {context}

            Question:
            {question}""",
            input_variables=["context","question"]
    )

    #create output parser
    parser=StrOutputParser()

    #create the chain
    chain=prompt | model | parser

    if "chat_history" not in st.session_state:
        st.session_state.chat_history=[]
    
    query=st.text_input("Ask a question about the PDF:")

    if query:
        docs=retriever.get_relevant_documents(query)
        context="\n".join([d.page_content for d in docs]) 

        answer=chain.invoke({"context":context,"question":query})

        st.session_state.chat_history.append({query,answer})

        st.write("### Answer:")
        st.write(answer)

        st.write("### Chat History")
        for q, a in st.session_state.chat_history:
            st.write(f"**Q:** {q}")
            st.write(f"**A:** {a}")





