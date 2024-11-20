import os

import gradio as gr
import nltk
from langchain.chains import RetrievalQA
from langchain.document_loaders import UnstructuredFileLoader
from langchain.prompts import PromptTemplate
from langchain.prompts.prompt import PromptTemplate
from langchain.vectorstores import FAISS
from paddle_embedding import PaddleNLPEmbeddings

from chatllm import ChatLLM

nltk.data.path.append('../nltk_data')
llm_model_dict = {
    'ChatGLM-6B': 'THUDM/chatglm-6b'
}

embedding_model_dict = {
    "rocketqa-zh-base-query": "rocketqa-zh-base-query-encoder",
    "rocketqa-zh-dureader": "rocketqa-zh-dureader-query-encoder",
    "rocketqa-zh-dureader-query": "rocketqa-zh-dureader-query-encoder",
    "rocketqa-zh-medium-query": "rocketqa-zh-medium-query-encoder",
    "rocketqa-zh-medium-para": "rocketqa-zh-medium-para-encoder"
    
}


def init_knowledge_vector_store(embedding_model, filepath):

    embeddings = PaddleNLPEmbeddings(
        model = embedding_model_dict[embedding_model])
    

    loader = UnstructuredFileLoader(filepath, mode="elements")
    docs = loader.load()

    vector_store = FAISS.from_documents(docs, embeddings)

    return vector_store


def get_knowledge_based_answer(query,
                               large_language_model,
                               vector_store,
                               VECTOR_SEARCH_TOP_K,
                               chat_history=[]):


    prompt_template = """Based on the following known information, answer the user's question concisely and professionally.
        If you cannot find the answer from it, please say "The question cannot be answered based on the known information" or "Not enough relevant information was provided". Do not add fabricated content to the answer.

        Known content:
        {context}

        Question:
        {question}"""
    prompt = PromptTemplate(template=prompt_template,
                            input_variables=["context", "question"])
    chatLLM = ChatLLM()

    knowledge_chain = RetrievalQA.from_llm(
        llm=chatLLM,
        retriever=vector_store.as_retriever(
            search_kwargs={"k": VECTOR_SEARCH_TOP_K}),
        prompt=prompt)
    knowledge_chain.combine_documents_chain.document_prompt = PromptTemplate(
        input_variables=["page_content"], template="{page_content}")

    knowledge_chain.return_source_documents = True

    result = knowledge_chain({"query": query})
    print('result')
    print(result)
    return result


def clear_session():
    return '', None


def predict(input: str,
            large_language_model: str,
            embedding_model: str,
            file_obj,
            VECTOR_SEARCH_TOP_K: int,
            history=None):
    if history == None:
        history = []
    print(file_obj.name)
    vector_store = init_knowledge_vector_store(embedding_model, file_obj.name)

    resp = get_knowledge_based_answer(
        query=input,
        large_language_model=large_language_model,
        vector_store=vector_store,
        VECTOR_SEARCH_TOP_K=VECTOR_SEARCH_TOP_K,
        chat_history=history,
    )
    print(resp['result'])
    history.append((input, resp['result']))
    return '', history, history


if __name__ == "__main__":
    block = gr.Blocks()
    with block as demo:
        gr.Markdown("""<h1><center>LangChain-ChatLLM-Webui</center></h1>
        <center><font size=3>
        This project is based on LangChain and a series of large language models, providing an automatic question-answering application powered by local knowledge. <br>
        The project currently provides an LLM based on <a href='https://github.com/THUDM/ChatGLM-6B' target="_blank">ChatGLM-6B </a> and multiple Embedding models including the rocketqa-zh series. It supports uploading text files in formats such as txt, docx, and md. <br>
        More diverse LLMs, Embeddings, and parameter options will be provided for users to try in the future. Follow the <a href='https://github.com/thomas-yanxin/LangChain-ChatGLM-Webui' target="_blank">GitHub repository</a>. <br>
        </center></font>
        """)
        with gr.Row():
            with gr.Column(scale=1):
                model_choose = gr.Accordion("Model Selection")
                with model_choose:
                    large_language_model = gr.Dropdown(
                        list(llm_model_dict.keys()),
                        label="large language model",
                        value="ChatGLM-6B")
                    embedding_model = gr.Dropdown(list(
                        embedding_model_dict.keys()),
                                                  label="Embedding model",
                                                  value="rocketqa-zh-dureader-query")

                VECTOR_SEARCH_TOP_K = gr.Slider(
                    1,
                    10,
                    value=6,
                    step=1,
                    label="vector search top k",
                    interactive=True)
                file = gr.File(label='Please upload a knowledge base file. Currently txt, docx, and md formats are supported',
                               file_types=['.txt', '.md', '.docx'])

            with gr.Column(scale=4):
                chatbot = gr.Chatbot(label='ChatLLM')
                message = gr.Textbox(label='Please enter your question')
                state = gr.State()

                with gr.Row():
                    clear_history = gr.Button("🧹 Clear Chat History")
                    send = gr.Button("🚀 Send")

                    send.click(predict,
                               inputs=[
                                   message, large_language_model,
                                   embedding_model, file, VECTOR_SEARCH_TOP_K,
                                   state
                               ],
                               outputs=[message, chatbot, state])
                    clear_history.click(fn=clear_session,
                                        inputs=[],
                                        outputs=[chatbot, state],
                                        queue=False)

                    message.submit(predict,
                                   inputs=[
                                       message, large_language_model,
                                       embedding_model, file,
                                       VECTOR_SEARCH_TOP_K, state
                                   ],
                                   outputs=[message, chatbot, state])
        gr.Markdown("""Reminder:<br>
        1. Before using, please upload your own knowledge file, and make sure the file does not contain certain special characters, otherwise an error will be returned. <br>
        2. If you have any usage questions, please provide feedback via the [GitHub Issues](https://github.com/thomas-yanxin/LangChain-ChatGLM-Webui/issues). <br>
        """)
    demo.queue().launch(server_name='0.0.0.0', share=True)
