# LangChain-ChatGLM-Webui

A Webui built with LangChain and the ChatGLM-6B series of models, providing a large-model question-answering application powered by a local knowledge base.

<p align="center">  
  <a href="./docs/deploy.md"><strong>Deployment Guide</strong></a> | <a href="./docs/update_history.md"><strong>Changelog</strong></a> | <a href="./docs/faq.md"><strong>FAQ</strong></a>
</p>

## 👏 Introduction

This is a Webui built with LangChain and the ChatGLM-6B series of models. It lets you query your own documents through a large language model combined with a local vector knowledge base.

Key features:

- Upload text files in `txt`, `docx`, `md`, and `pdf` formats as a knowledge base.
- Supports the ChatGLM-6B series and the Belle series of large language models.
- Supports multiple Embedding models, including [GanymedeNil/text2vec-large-chinese](https://huggingface.co/GanymedeNil/text2vec-large-chinese), [nghuyong/ernie-3.0-base-zh](https://huggingface.co/nghuyong/ernie-3.0-base-zh), and [nghuyong/ernie-3.0-nano-zh](https://huggingface.co/nghuyong/ernie-3.0-nano-zh).
- Ships with HuggingFace, ModelScope, and PaddlePaddle variants.

<details><summary><b>HuggingFace Demo</b></summary>

![](./img/demo_hf.jpg)

</details>
<details><summary><b>ModelScope Demo</b></summary>

![](./img/demo_ms.jpg)

</details>

## 🚀 Usage

Both a ModelScope version and a HuggingFace version are provided.

**Requires Python >= 3.8.1**

For detailed instructions, see the [Deployment Guide](./docs/deploy.md).

Quick start (HuggingFace version):

```bash
git clone https://github.com/jeremiasaguero0322/Lag-chat-webui.git
cd Lag-chat-webui
pip install -r requirements.txt
python3 app.py
```

## 🧩 Supported Models

| Large Language Model  |            Embedding Model            |
| :-------------------: | :-----------------------------------: |
|      ChatGLM-6B       |        text2vec-large-chinese         |
|    ChatGLM-6B-int8    |           ernie-3.0-base-zh           |
|    ChatGLM-6B-int4    |           ernie-3.0-nano-zh           |
|  ChatGLM-6B-int4-qe   |          ernie-3.0-xbase-zh           |
|     Vicuna-7b-1.1     |         simbert-base-chinese          |
|    Vicuna-13b-1.1     | paraphrase-multilingual-MiniLM-L12-v2 |
|   BELLE-LLaMA-7B-2M   |                                       |
|  BELLE-LLaMA-13B-2M   |                                       |
|  internlm-chat-7b-8k  |                                       |
| internlm-chat-7b-v1_1 |                                       |
|   internlm-chat-7b    |                                       |

## 💪 Changelog

For details, see the [Changelog](./docs/update_history.md).

The project is in active development, with plenty of room for new features and optimization. Contributions are welcome.

## ❤️ Citation

1. [ChatGLM-6B](https://github.com/THUDM/ChatGLM-6B): An Open Bilingual Dialogue Language Model
2. [LangChain](https://github.com/hwchase17/langchain): Building applications with LLMs through composability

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

## 🙇 Acknowledgements

This project builds on the work of the broader open-source community, including the LangChain and ChatGLM-6B projects and the authors of the supported Embedding models.

## 📄 License

This project is released under the [Apache-2.0](./LICENSE) license.
