# Deployment Guide

## Direct Installation

### Environment Setup

**This project requires Python>=3.8.1, with torch installed by default**

1. Clone this project. You can run the following in your own terminal: `git clone https://github.com/thomas-yanxin/LangChain-ChatGLM-Webui.git`. If you have network issues accessing GitHub, you can also run: `https://openi.pcl.ac.cn/Learning-Develop-Union/LangChain-ChatGLM-Webui.git`
2. Enter the project directory: `cd LangChain-ChatGLM-Webui`
3. Install the dependencies: `pip install -r requirements.txt`. Users in mainland China can set a mirror source (e.g. the Tsinghua mirror) to speed up the download.

Note: If you want to install and test the ModelScope version, you need to additionally install the ModelScope package: `pip install modelscope==1.4.3 -f https://modelscope.oss-cn-beijing.aliyuncs.com/releases/repo.html `

Docker image recommended for deployment on the [OpenI community](https://openi.pcl.ac.cn/Learning-Develop-Union/LangChain-ChatGLM-Webui): `dockerhub.pcl.ac.cn:5000/user-images/openi:LangChain-ChatLLM-2.0`

### Launching the Program

* HuggingFace version

Run the following command in the terminal: `python3 app.py`

* ModelScope version

1. Enter the modelscope directory: `cd modelscope`
2. Run the command: `python3 app.py`

## Running in the Docker Base Environment

1. Run the image: `docker run -it --rm --runtime=nvidia --gpus all --network host registry.cn-beijing.aliyuncs.com/public-development-resources/langchain-chatglm-webui:Base bash`
2. Clone the project: `git clone https://github.com/thomas-yanxin/LangChain-ChatGLM-Webui.git`
3. Enter the project directory: `cd LangChain-ChatGLM-Webui`
4. Install the dependencies: `pip3 install -r requirements.txt`
5. Run app.py: `python3 app.py`

## Running with Docker (Beginner-Friendly)

1. Run the image: `docker run -d --name langchain-ChatGLM-webui --runtime=nvidia --gpus all --network host registry.cn-beijing.aliyuncs.com/public-development-resources/langchain-chatglm-webui:latest`
2. Access the service: `http://ip:7860`
3. Runtime environment; the image is about 14G in size.
4. For nvidia-runtime, please refer to: [container-toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/install-guide.html)
5. Local model placement directories:  
 BELLE-LLaMA-Local:/pretrainmodel/belle  
 Vicuna-Local:/pretrainmodel/vicuna  
 ChatGLM-Local:/pretrainmodel/chatglm

6. Mount the cache directory so that restarting or updating the container does not require re-downloading the models.  
 `-v langchain-ChatGLM-webui-cache:/root/.cache/`

## Jina Serving API

1. Start the service: `lc-serve deploy local jina_serving`

2. Run the curl command to initialize the model  

```bash
curl -X 'POST' \
  'http://localhost:8080/reinit_model' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
    "large_language_model": "ChatGLM-6B-int8",
    "embedding_model": "text2vec-base"
  }'
```

3. Run the curl command to build the vector store

```bash
curl -X 'POST' \
  'http://localhost:8080/vector_store' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
    "file_path": "./README.md"
  }'
```

4. Run the curl command to send an instruction

```bash
curl -X 'POST' \
  'http://localhost:8080/predict' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
    "input": "What are the specific limitations of ChatGLM-6B?"
    "use_web": true, 
    "top_k": 3,  
    "history_len": 1, 
    "temperature": 0.01, 
    "top_p": 0.1, 
    "history": []
  }'
```

5. Quick start of the Docker API service

```bash
docker run -d --name LangChain-ChatGLM-Webui --runtime=nvidia --gpus all --network host registry.cn-beijing.aliyuncs.com/public-development-resources/langchain-chatglm-webui:api
```
