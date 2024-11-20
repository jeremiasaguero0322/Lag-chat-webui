# Changelog

## May 20 2023

1. Local storage of the vector store

## May 19 2023

1. Provided a PaddlePaddle version and AIStudio environment

## Apr 28 2023

1. Added recommended Embedding Models
2. Fixed the issue where modelscope referenced chatglm_llm incorrectly
3. Fixed related comment issues
4. Updated the WeChat group QR code
5. Improved the FAQ and deployment documentation
6. Added the Vicuna-13B-1.1 model
7. Changed the vector store to Qdrant (experimental)

## Apr 27 2023

1. Optimized the Jina Serving API to support batch files

## Apr 26 2023

1. Added Jina Serving API calls
2. Improved the README description
3. Fixed potential issues when switching models
4. Fixed the curl command for Jina Serving
5. Added a model cache directory @[AliscaCL](https://github.com/AliscaCL)
6. Updated the Docker image address @[online2311](https://github.com/online2311)
7. Added multiple parameters when launching gradio @[godlockin](https://github.com/godlockin)
8. Fixed dependency conflicts during installation @[online2311](https://github.com/online2311)

## Apr 25 2023

1. Uploaded the project image to Alibaba Cloud: `registry.cn-beijing.aliyuncs.com/public-development-resources/langchain-chatglm-webui:latest`
2. Improved the Docker deployment instructions
3. Provided a separate config.py configuration file
4. Added aria2c unzip to the Dockerfile
5. Optimized the Dockerfile
6. Added local Models parameters to config.py
7. Built a base image: `registry.cn-beijing.aliyuncs.com/public-development-resources/langchain-chatglm-webui:Base`  

The above was contributed by [@online2311](https://github.com/online2311)

## Apr 24 2023

1. Provided group chat communication
2. Updated the Dockerfile and requirements.txt

## Apr 22 2023

1. Optimized the model loading mechanism
2. Fixed inference bugs for different series of models
3. Changed parameters to not trigger model reloading
4. Added support for the Belle series of models
5. Optimized the UI design
6. Improved the README description

## Apr 21 2023

1. Provided support for the `Vicuna` model
2. The ModelScope version supports Web Search
3. Added support for `ViT-B-32::laion2b-s34b-b79k` Embedding Inference provided by Jina.ai on the [HuggingFace](https://huggingface.co/spaces/thomas-yanxin/LangChain-ChatLLM) and [ModelScope](https://www.modelscope.cn/studios/AI-ModelScope/LangChain-ChatLLM/summary) apps

## Apr 20 2023

1. Optimized support for `.pdf`
2. Optimized the UI design
3. Updated the description of the Docker image
4. Provided an online demo on HuggingFace
5. Improved the README description

## Apr 19 2023

1. Provided a video deployment tutorial
2. Provided Docker deployment and a text tutorial
3. Supported multi-GPU inference for ChatGLM-6B
4. Added external access support
5. Added ChatGLM-6b-local and a local model loading path
6. Fixed the error where text2vec could not be loaded

The above items 2-6 were contributed by the community member [@online2311](https://github.com/online2311)

## Apr 18 2023

1. Updated the ModelScope version
2. Improved the README description

## Apr 17 2023

1. Provided deployment documentation
2. Supported the `.pdf` format
3. Updated the Docker image address
4. Improved the README description

## Apr 16 2023

1. Provided model download links
2. Improved the Prompt design
3. Fixed the context bug
4. Supported more LLMs and Embedding Models
5. Synchronously updated the ModelScope version
6. Improved the README description

## Apr 15 2023

1. Improved the README description

## Apr 14 2023

1. Provided an offline `nltk_data` dependency file, so users no longer need to download it again
2. Supported context
3. Added supported Embedding Models
4. Added the parameters `history_len`, `temperature`, and `top_p`
5. Synchronously updated the ModelScope version
6. Improved the README description

## Apr 13 2023

1. Provided a ModelScope version that supports online demos
2. Used `RetrievalQA` from langchain to replace the previously chosen `ChatVectorDBChain`
3. Provided the selectable parameter `VECTOR_SEARCH_TOP_K`
4. Removed the incorrect Docker address that was provided

## Apr 12 2023

1. Added the definition of the inference device for the Embedding Model

## Apr 11 2023

1. Provided a deployment image
2. Improved the README description

## Apr 10 2023

1. Provided multiple LLMs and Embedding Models to choose from
2. Added a VRAM cleanup mechanism
3. Improved the README description

## Apr 10 2023

1. Initialized the repository, submitted the README and License
2. Submitted the basic key code: app.py and chatglm_llm.py
3. Supported the ChatGLM-6B LLM and the GanymedeNil/text2vec-large-chinese Embedding Model
