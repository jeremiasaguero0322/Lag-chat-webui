<img src='./img/bg.jpg'>
 <p align="center">
  <a href="https://github.com/thomas-yanxin/LangChain-ChatGLM-Webui"><img src="https://img.shields.io/badge/GitHub-24292e" alt="github"></a>
  <a href="https://huggingface.co/spaces/thomas-yanxin/LangChain-ChatLLM"><img src="https://img.shields.io/badge/HuggingFace-yellow" alt="HuggingFace"></a>
  <a href="https://modelscope.cn/studios/AI-ModelScope/LangChain-ChatLLM/summary"><img src="https://img.shields.io/badge/ModelScope-blueviolet" alt="modelscope"></a>
  <a href="https://openxlab.org.cn/apps/detail/thomas-yanxin/LangChain-ChatLLM"><img src="https://cdn-static.openxlab.org.cn/app-center/openxlab_app.svg" alt="openxlab"></a> 
  <a href="https://openi.pcl.ac.cn/Learning-Develop-Union/LangChain-ChatGLM-Webui"><img src="https://img.shields.io/badge/-OpenI-337AFF" alt="OpenI"></a>
  <a href="https://aistudio.baidu.com/aistudio/projectdetail/6195067"><img src="https://img.shields.io/badge/-AIStudio-2135E8" alt="AIStudio"></a>
   <a href="https://www.bilibili.com/video/BV1So4y1L7Hb/?share_source=copy_web&vd_source=8162f92b2a1a94035ca9e4e0f6e1860a"><img src="https://img.shields.io/badge/-bilibili-ff69b4" alt="bilibili"></a> 

</p> 
<div align="center">

![stars](https://img.shields.io/github/stars/thomas-yanxin/LangChain-ChatGLM-Webui) [![contributors](https://img.shields.io/github/contributors/thomas-yanxin/LangChain-ChatGLM-Webui)](https://github.com/thomas-yanxin/LangChain-ChatGLM-Webui/graphs/contributors) [![issues](http://isitmaintained.com/badge/open/thomas-yanxin/LangChain-ChatGLM-Webui.svg)](https://github.com/thomas-yanxin/LangChain-ChatGLM-Webui/issues) [![pull requests](https://img.shields.io/github/issues-pr/thomas-yanxin/LangChain-ChatGLM-Webui?color=orange)](https://github.com/thomas-yanxin/LangChain-ChatGLM-Webui/pulls)

</p>
</div>

<p align="center">  
   <a href="https://www.bilibili.com/video/BV1So4y1L7Hb/?share_source=copy_web&vd_source=8162f92b2a1a94035ca9e4e0f6e1860a"><strong>Video</strong></a> | <a href="https://huggingface.co/spaces/thomas-yanxin/LangChain-ChatLLM"><strong>Online Demo</strong></a> | <a href="https://github.com/thomas-yanxin/LangChain-ChatGLM-Webui/blob/master/docs/deploy.md"><strong>Deployment Guide</strong></a>| <a href="https://github.com/thomas-yanxin/LangChain-ChatGLM-Webui/blob/master/docs/update_history.md"><strong>Changelog</strong></a> | <a href="https://github.com/thomas-yanxin/LangChain-ChatGLM-Webui/blob/master/docs/faq.md"><strong>FAQ</strong></a> 

</p>

## 🔥 Project Demo

This project provides online demos hosted on the [HuggingFace community](https://huggingface.co/spaces/thomas-yanxin/LangChain-ChatLLM), [OpenXLab](https://openxlab.org.cn/apps/detail/thomas-yanxin/LangChain-ChatLLM), [ModelScope community](https://modelscope.cn/studios/AI-ModelScope/LangChain-ChatLLM/summary), and the [PaddlePaddle AIStudio community](https://aistudio.baidu.com/aistudio/projectdetail/6195067). Try them out and share your feedback!  

## 👏 Project Introduction

Inspired by [langchain-ChatGLM](https://github.com/imClumsyPanda/langchain-ChatGLM), this is a Webui built with LangChain and the ChatGLM-6B series of models, providing a large-model application powered by local knowledge.

It currently supports uploading text files in formats such as txt, docx, md, and pdf, and provides model files including the ChatGLM-6B series and the Belle series, as well as Embedding models such as [GanymedeNil/text2vec-large-chinese](https://huggingface.co/GanymedeNil/text2vec-large-chinese), [nghuyong/ernie-3.0-base-zh](https://huggingface.co/nghuyong/ernie-3.0-base-zh), and [nghuyong/ernie-3.0-nano-zh](https://huggingface.co/nghuyong/ernie-3.0-nano-zh).

<details><summary><b>HuggingFace Demo</b></summary>

![](./img/demo_hf.jpg)

</details>
<details><summary><b>ModelScope Demo</b></summary>

![](./img/demo_ms.jpg)

</details>

## 🚀 Usage

Both a ModelScope version and a HuggingFace version are provided.  
**Requires Python>=3.8.1**  

For a detailed deployment tutorial, see: [Deployment Guide](./docs/deploy.md) | [Video Tutorial](https://www.bilibili.com/video/BV1No4y1b7eu/)

### Supported Models

If you encounter network issues, you can [find all the models used in this project here](https://openi.pcl.ac.cn/Learning-Develop-Union/LangChain-ChatGLM-Webui/datasets):   
| large language model | Embedding model |
| :----: | :----: |
| ChatGLM-6B | text2vec-large-chinese |
| ChatGLM-6B-int8 | ernie-3.0-base-zh |
| ChatGLM-6B-int4 | ernie-3.0-nano-zh |
| ChatGLM-6B-int4-qe | ernie-3.0-xbase-zh | 
| Vicuna-7b-1.1 | simbert-base-chinese | 
| Vicuna-13b-1.1 | paraphrase-multilingual-MiniLM-L12-v2 | 
| BELLE-LLaMA-7B-2M |  | 
| BELLE-LLaMA-13B-2M | | 
| internlm-chat-7b-8k | | 
| internlm-chat-7b-v1_1 | | 
| internlm-chat-7b | | 

## 💪 Changelog

For details, see: [Changelog](./docs/update_history.md)

The project is in its early stages, with plenty of room for new features and optimization. Interested community members are welcome to join in!

## ❤️ Citation

1. [ChatGLM-6B](https://github.com/THUDM/ChatGLM-6B): ChatGLM-6B: An Open Bilingual Dialogue Language Model
2. [LangChain](https://github.com/hwchase17/langchain): Building applications with LLMs through composability
3. [langchain-ChatGLM](https://github.com/imClumsyPanda/langchain-ChatGLM): A ChatGLM application implementation based on local knowledge
<details><summary><b>ChatGLM Paper Citation</b></summary>

```
@inproceedings{
  zeng2023glm-130b,
  title={{GLM}-130B: An Open Bilingual Pre-trained Model},
  author={Aohan Zeng and Xiao Liu and Zhengxiao Du and Zihan Wang and Hanyu Lai and Ming Ding and Zhuoyi Yang and Yifan Xu and Wendi Zheng and Xiao Xia and Weng Lam Tam and Zixuan Ma and Yufei Xue and Jidong Zhai and Wenguang Chen and Zhiyuan Liu and Peng Zhang and Yuxiao Dong and Jie Tang},
  booktitle={The Eleventh International Conference on Learning Representations (ICLR)},
  year={2023},
  url={https://openreview.net/forum?id=-Aw0rrrPUF}
}
```

```
@inproceedings{du2022glm,
  title={GLM: General Language Model Pretraining with Autoregressive Blank Infilling},
  author={Du, Zhengxiao and Qian, Yujie and Liu, Xiao and Ding, Ming and Qiu, Jiezhong and Yang, Zhilin and Tang, Jie},
  booktitle={Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)},
  pages={320--335},
  year={2022}
}
```

</details>
<details><summary><b>BELLE Paper Citation</b></summary>

```
@misc{BELLE,
  author = {Yunjie Ji, Yong Deng, Yan Gong, Yiping Peng, Qiang Niu, Baochang Ma and Xiangang Li},
  title = {BELLE: Be Everyone's Large Language model Engine },
  year = {2023},
  publisher = {GitHub},
  journal = {GitHub repository},
  howpublished = {\url{https://github.com/LianjiaTech/BELLE}},
}
@article{belle2023exploring,
  title={Exploring the Impact of Instruction Data Scaling on Large Language Models: An Empirical Study on Real-World Use Cases},
  author={Yunjie Ji, Yong Deng, Yan Gong, Yiping Peng, Qiang Niu, Lei Zhang, Baochang Ma, Xiangang Li},
  journal={arXiv preprint arXiv:2303.14742},
  year={2023}
}
```

</details>

## 🙇‍ ‍Acknowledgements

1. [langchain-ChatGLM](https://github.com/imClumsyPanda/langchain-ChatGLM) for providing the base framework
2. [ModelScope](https://modelscope.cn/home) for providing the showcase space
3. [OpenI](https://openi.pcl.ac.cn/) for providing debugging compute
4. [langchain-serve](https://github.com/jina-ai/langchain-serve) for providing a very simple serving method
5. In addition, thanks to everyone in the community for their attention and support for this project!
<a href="https://github.com/thomas-yanxin/LangChain-ChatGLM-Webui/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=thomas-yanxin/LangChain-ChatGLM-Webui" />
</a>

## 🌟 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=thomas-yanxin/LangChain-ChatGLM-Webui&type=Date)](https://star-history.com/#thomas-yanxin/LangChain-ChatGLM-Webui&Date)
