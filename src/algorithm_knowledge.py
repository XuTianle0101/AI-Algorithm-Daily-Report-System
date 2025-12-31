# AI Algorithm Knowledge Base
# Contains the most representative and cutting-edge machine learning algorithms

ALGORITHMS = [
    # ========== Basic Machine Learning Algorithms ==========
    {
        "name": "Linear Regression",
        "english_name": "Linear Regression",
        "category": "Basic Machine Learning",
        "keywords": ["线性回归", "Linear Regression", "最小二乘法", "回归分析", "监督学习"],
        "difficulty": "beginner",
        "year": 1805,
        "description": "Linear Regression is the most fundamental regression algorithm, used to establish linear relationships between independent and dependent variables.",
        "origins": "In 1805, Adrien-Marie Legendre first proposed the least squares method for celestial orbit calculations.",
        "applications": ["房价预测", "股票分析", "销售预测", "科学研究"]
    },
    {
        "name": "Logistic Regression",
        "english_name": "Logistic Regression",
        "category": "Basic Machine Learning",
        "keywords": ["逻辑回归", "Logistic Regression", "分类", "Sigmoid函数", "监督学习"],
        "difficulty": "beginner",
        "year": 1958,
        "description": "Although named regression, logistic regression is actually a classic binary classification algorithm that uses the Sigmoid function to map outputs to probability space.",
        "origins": "In 1958, David Cox formally proposed the logistic regression model, initially used for dose-response analysis in biostatistics.",
        "applications": ["垃圾邮件检测", "信用评分", "疾病诊断", "用户流失预测"]
    },
    {
        "name": "Decision Tree",
        "english_name": "Decision Tree",
        "category": "Basic Machine Learning",
        "keywords": ["决策树", "Decision Tree", "信息增益", "基尼系数", "特征分裂"],
        "difficulty": "beginner",
        "year": 1963,
        "description": "Decision Tree is a tree-structured supervised learning algorithm that recursively partitions data into smaller subsets for classification or regression.",
        "origins": "In 1963, Morgan and Sonquist first proposed the ID3 algorithm in social science research. In 1986, Quinlan proposed the C4.5 algorithm.",
        "applications": ["信用评估", "医疗诊断", "客户分群", "游戏AI"]
    },
    {
        "name": "Support Vector Machine",
        "english_name": "Support Vector Machine (SVM)",
        "category": "Basic Machine Learning",
        "keywords": ["SVM", "支持向量机", "核函数", "最大间隔", "分类"],
        "difficulty": "intermediate",
        "year": 1963,
        "description": "Support Vector Machine is a powerful classification algorithm that makes classification decisions by finding hyperplanes that maximize the margin between classes.",
        "origins": "In 1963, Vapnik and Chervonenkis proposed the original concept of Support Vector Machines. In 1992, Vapnik introduced the kernel trick.",
        "applications": ["文本分类", "图像识别", "生物信息学", "入侵检测"]
    },
    {
        "name": "K-Nearest Neighbors",
        "english_name": "K-Nearest Neighbors (KNN)",
        "category": "Basic Machine Learning",
        "keywords": ["KNN", "K近邻", "距离度量", "懒惰学习", "分类"],
        "difficulty": "beginner",
        "year": 1967,
        "description": "K-Nearest Neighbors is an instance-based learning algorithm that makes predictions by finding the K most similar neighbors from the training set to a new sample.",
        "origins": "In 1967, Cover and Hart formally proposed the KNN algorithm, one of the simplest algorithms in machine learning.",
        "applications": ["推荐系统", "图像分类", "异常检测", "模式识别"]
    },
    
    # ========== Ensemble Learning Algorithms ==========
    {
        "name": "Random Forest",
        "english_name": "Random Forest",
        "category": "Ensemble Learning",
        "keywords": ["随机森林", "Random Forest", "Bagging", "决策树集成", "特征随机性"],
        "difficulty": "intermediate",
        "year": 2001,
        "description": "Random Forest is an ensemble learning method that improves overall performance and generalization by constructing multiple decision trees and aggregating their predictions.",
        "origins": "In 2001, Leo Breiman formally proposed the Random Forest algorithm, combining Bagging and random feature selection concepts.",
        "applications": ["特征重要性分析", "信用评分", "生态学建模", "医学诊断"]
    },
    {
        "name": "Gradient Boosting Decision Tree",
        "english_name": "Gradient Boosting Decision Tree (GBDT)",
        "category": "Ensemble Learning",
        "keywords": ["GBDT", "梯度提升", "Boosting", "决策树集成", "残差学习"],
        "difficulty": "advanced",
        "year": 1999,
        "description": "Gradient Boosting Decision Tree is a Boosting ensemble algorithm that iteratively adds new trees to correct errors from previous trees, finally combining all tree results.",
        "origins": "In 1999, Jerome Friedman proposed the gradient boosting framework, which became the foundation for algorithms like XGBoost and LightGBM.",
        "applications": ["Kaggle竞赛", "搜索排序", "点击率预测", "金融风控"]
    },
    
    # ========== Deep Learning Foundation Algorithms ==========
    {
        "name": "Convolutional Neural Network",
        "english_name": "Convolutional Neural Network (CNN)",
        "category": "Deep Learning",
        "keywords": ["CNN", "卷积神经网络", "卷积核", "池化", "图像处理", "特征提取"],
        "difficulty": "intermediate",
        "year": 1980,
        "description": "Convolutional Neural Network is a deep learning architecture specialized for processing grid-like data, automatically learning spatial hierarchical features of images through convolution operations.",
        "origins": "In 1980, Fukushima proposed the Neocognitron. In 1998, LeCun proposed LeNet-5 for handwritten digit recognition. In 2012, AlexNet achieved breakthrough results in the ImageNet competition.",
        "applications": ["图像分类", "目标检测", "人脸识别", "医学影像分析", "自动驾驶"]
    },
    {
        "name": "Recurrent Neural Network",
        "english_name": "Recurrent Neural Network (RNN)",
        "category": "Deep Learning",
        "keywords": ["RNN", "循环神经网络", "序列模型", "隐藏状态", "时间序列"],
        "difficulty": "intermediate",
        "year": 1986,
        "description": "Recurrent Neural Network is a class of neural networks specialized for processing sequential data, capturing temporal dependencies in sequences through hidden states.",
        "origins": "In 1986, the Hopfield network laid the foundation. In 1990, Elman proposed the prototype of modern RNN (Elman network).",
        "applications": ["语言建模", "机器翻译", "语音识别", "时间序列预测"]
    },
    {
        "name": "Long Short-Term Memory",
        "english_name": "Long Short-Term Memory (LSTM)",
        "category": "Deep Learning",
        "keywords": ["LSTM", "长短期记忆", "门控机制", "梯度消失", "长序列依赖"],
        "difficulty": "intermediate",
        "year": 1997,
        "description": "Long Short-Term Memory is a variant of RNN that solves the vanishing gradient problem of standard RNNs through carefully designed gating mechanisms, capable of learning long-range dependencies.",
        "origins": "In 1997, Hochreiter and Schmidhuber formally proposed the LSTM architecture, a milestone work in deep learning history.",
        "applications": ["机器翻译", "文本生成", "语音识别", "音乐生成", "手写识别"]
    },
    {
        "name": "Attention Mechanism",
        "english_name": "Attention Mechanism",
        "category": "Deep Learning",
        "keywords": ["注意力机制", "Attention", "Query-Key-Value", "自注意力", "Transformer"],
        "difficulty": "advanced",
        "year": 2014,
        "description": "Attention Mechanism is a mechanism that allows models to dynamically focus on important parts of input, representing core technology in modern deep learning especially natural language processing.",
        "origins": "In 2014, Bahdanau et al. first applied attention mechanism to machine translation. In 2015, Luong et al. proposed more refined attention forms.",
        "applications": ["机器翻译", "图像描述", "文档摘要", "推荐系统"]
    },
    
    # ========== Transformer Architecture ==========
    {
        "name": "Transformer",
        "english_name": "Transformer",
        "category": "Transformer Architecture",
        "keywords": ["Transformer", "自注意力", "位置编码", "编码器-解码器", "Attention is All You Need"],
        "difficulty": "advanced",
        "year": 2017,
        "description": "Transformer is a neural network architecture completely based on attention mechanisms, abandoning recurrent and convolutional structures, showing excellent performance on sequence modeling tasks.",
        "origins": "In 2017, Vaswani et al. published the groundbreaking paper 'Attention Is All You Need', proposing the Transformer architecture that completely changed the development direction of the NLP field.",
        "applications": ["机器翻译", "文本生成", "BERT预训练", "GPT系列", "语音处理"]
    },
    
    # ========== Pre-trained Language Models ==========
    {
        "name": "BERT",
        "english_name": "Bidirectional Encoder Representations from Transformers (BERT)",
        "category": "Pre-trained Language Models",
        "keywords": ["BERT", "双向编码器", "预训练", "掩码语言模型", "下一句预测"],
        "difficulty": "advanced",
        "year": 2018,
        "description": "BERT is a bidirectional pre-trained language model based on Transformer encoders that learns universal language representations through masked language modeling and next sentence prediction tasks.",
        "origins": "In 2018, Google AI Language team published the BERT paper, proposing the bidirectional pre-training + fine-tuning paradigm, achieving breakthroughs in multiple NLP benchmark tests.",
        "applications": ["文本分类", "命名实体识别", "问答系统", "句子相似度判断"]
    },
    {
        "name": "GPT Series",
        "english_name": "Generative Pre-trained Transformer (GPT)",
        "category": "Pre-trained Language Models",
        "keywords": ["GPT", "生成式预训练", "自回归语言模型", "零样本学习", "OpenAI"],
        "difficulty": "advanced",
        "year": 2018,
        "description": "GPT series are autoregressive language models based on Transformer decoders that demonstrate powerful language generation and reasoning capabilities through large-scale unsupervised pre-training and instruction fine-tuning.",
        "origins": "In 2018, OpenAI published the GPT-1 paper. In 2019, GPT-2 demonstrated zero-shot capabilities. In 2020, GPT-3 attracted global attention. In 2022, ChatGPT was launched, and in 2024, GPT-4 was released.",
        "applications": ["对话系统", "代码生成", "文本创作", "问答系统", "数据分析"]
    },
    {
        "name": "RoBERTa",
        "english_name": "Robustly Optimized BERT Approach (RoBERTa)",
        "category": "Pre-trained Language Models",
        "keywords": ["RoBERTa", "BERT优化", "动态掩码", "更大batch", "预训练"],
        "difficulty": "advanced",
        "year": 2019,
        "description": "RoBERTa is an optimized version of BERT that achieves better performance by removing the next sentence prediction task, using dynamic masking, larger batch sizes, and longer training time.",
        "origins": "In 2019, Facebook AI Research published the RoBERTa paper, systematically studying various BERT training strategies and optimizing them.",
        "applications": ["文本分类", "情感分析", "命名实体识别", "阅读理解"]
    },
    
    # ========== Generative Models ==========
    {
        "name": "Generative Adversarial Network",
        "english_name": "Generative Adversarial Network (GAN)",
        "category": "Generative Models",
        "keywords": ["GAN", "生成对抗网络", "生成器", "判别器", "对抗训练"],
        "difficulty": "advanced",
        "year": 2014,
        "description": "Generative Adversarial Network is a generative model that trains two neural networks to compete against each other through adversarial training, where the generator tries to fool the discriminator and the discriminator tries to distinguish between real and generated samples.",
        "origins": "In 2014, Ian Goodfellow et al. published the groundbreaking GAN paper, considered one of the most important innovations in deep learning.",
        "applications": ["图像生成", "超分辨率", "图像翻译", "数据增强", "艺术创作"]
    },
    {
        "name": "Variational Autoencoder",
        "english_name": "Variational Autoencoder (VAE)",
        "category": "Generative Models",
        "keywords": ["VAE", "变分自编码器", "潜在空间", "重参数化技巧", "生成模型"],
        "difficulty": "advanced",
        "year": 2013,
        "description": "Variational Autoencoder is a generative model that combines autoencoders with probabilistic graphical models, generating new samples by learning the latent distribution of data.",
        "origins": "In 2013, Kingma and Welling published the VAE paper, cleverly combining variational inference with deep learning, ushering in a new era of generative models.",
        "applications": ["图像生成", "异常检测", "数据压缩", "药物分子生成"]
    },
    {
        "name": "Diffusion Model",
        "english_name": "Diffusion Model",
        "category": "Generative Models",
        "keywords": ["扩散模型", "Diffusion", "去噪扩散", "DDPM", "图像生成", "Stable Diffusion"],
        "difficulty": "advanced",
        "year": 2015,
        "description": "Diffusion Model is a class of generative models that learn the reverse denoising process by simulating data diffusion processes, recently surpassing GANs in image generation quality.",
        "origins": "In 2015, Sohl-Dickstein et al. proposed diffusion probabilistic models. In 2020, Ho et al. proposed DDPM. In 2022, applications like Stable Diffusion exploded.",
        "applications": ["文本到图像生成", "视频生成", "图像编辑", "分子设计"]
    },
    
    # ========== Large Model Fine-tuning Techniques ==========
    {
        "name": "LoRA",
        "english_name": "Low-Rank Adaptation (LoRA)",
        "category": "Large Model Fine-tuning",
        "keywords": ["LoRA", "低秩适配", "参数高效微调", "大模型", "Adapter"],
        "difficulty": "advanced",
        "year": 2021,
        "description": "LoRA is a parameter-efficient fine-tuning technique that achieves efficient adaptation of large models by adding low-rank decomposition matrices next to the pre-trained model weights.",
        "origins": "In 2021, Microsoft researchers published the LoRA paper, proposing efficient fine-tuning of large language models by training only a very small number of parameters.",
        "applications": ["大语言模型微调", "领域适应", "指令微调", "RLHF"]
    },
    {
        "name": "Prompt Learning",
        "english_name": "Prompt Learning",
        "category": "Large Model Applications",
        "keywords": ["Prompt Engineering", "提示工程", "Few-shot学习", "In-Context Learning", "模板设计"],
        "difficulty": "intermediate",
        "year": 2020,
        "description": "Prompt Learning is a technique that guides large language models to produce desired outputs by designing specific input templates, achieving multiple tasks without modifying model parameters.",
        "origins": "In 2020, the GPT-3 paper demonstrated powerful few-shot capabilities, sparking a research boom in prompt engineering. Advanced techniques like Chain-of-Thought and Self-Check emerged subsequently.",
        "applications": ["问答系统", "代码生成", "文本分类", "推理任务"]
    },
    {
        "name": "Chain-of-Thought Prompting",
        "english_name": "Chain-of-Thought (CoT) Prompting",
        "category": "Large Model Reasoning",
        "keywords": ["思维链", "Chain-of-Thought", "CoT", "推理", "逐步思考"],
        "difficulty": "advanced",
        "year": 2022,
        "description": "Chain-of-Thought Prompting is a prompting technique that enhances reasoning capabilities by guiding large language models to generate intermediate reasoning steps, especially suitable for complex reasoning tasks.",
        "origins": "In 2022, the Google Research team published the CoT paper, proving that making models 'think step by step' significantly improves performance on math and reasoning tasks.",
        "applications": ["数学推理", "逻辑推理", "常识推理", "多步问题求解"]
    },
    
    # ========== Multimodal Models ==========
    {
        "name": "CLIP",
        "english_name": "Contrastive Language-Image Pre-training (CLIP)",
        "category": "Multimodal Models",
        "keywords": ["CLIP", "多模态", "对比学习", "图文匹配", "零样本分类"],
        "difficulty": "advanced",
        "year": 2021,
        "description": "CLIP is a multimodal model that connects vision and language, trained on large-scale image-text data through contrastive learning, achieving powerful zero-shot visual classification capabilities.",
        "origins": "In 2021, OpenAI published the CLIP paper, proposing the paradigm of learning visual concepts from natural language supervision, ushering in a new era of multimodal learning.",
        "applications": ["零样本图像分类", "图文检索", "图像生成引导", "视觉问答"]
    },
    {
        "name": "Vision Transformer",
        "english_name": "Vision Transformer (ViT)",
        "category": "Multimodal Models",
        "keywords": ["ViT", "视觉Transformer", "图像分块", "Patch Embedding", "注意力机制"],
        "difficulty": "advanced",
        "year": 2020,
        "description": "Vision Transformer applies the standard Transformer architecture to image recognition, breaking CNN's monopoly in visual tasks by splitting images into patch sequences and using self-attention mechanisms for processing.",
        "origins": "In 2020, the Google Research team published the ViT paper, proving that pure Transformers can also achieve excellent results on image classification tasks.",
        "applications": ["图像分类", "目标检测", "图像分割", "视频理解"]
    },
    
    # ========== Reinforcement Learning ==========
    {
        "name": "Deep Q-Network",
        "english_name": "Deep Q-Network (DQN)",
        "category": "Reinforcement Learning",
        "keywords": ["DQN", "深度Q网络", "强化学习", "Q-Learning", "经验回放", "Atari游戏"],
        "difficulty": "advanced",
        "year": 2013,
        "description": "Deep Q-Network combines deep learning and reinforcement learning, using neural networks to approximate Q-functions, enabling agents to learn control strategies directly from high-dimensional perceptual inputs.",
        "origins": "In 2013, DeepMind published the DQN paper, achieving human-level performance in Atari games, ushering in a new era of deep reinforcement learning.",
        "applications": ["游戏AI", "机器人控制", "自动驾驶", "资源调度"]
    },
    {
        "name": "Policy Gradient Methods",
        "english_name": "Policy Gradient Methods",
        "category": "Reinforcement Learning",
        "keywords": ["策略梯度", "Policy Gradient", "REINFORCE", "Actor-Critic", "策略优化"],
        "difficulty": "advanced",
        "year": 1999,
        "description": "Policy Gradient Methods are a class of reinforcement learning methods that directly optimize policy parameters, learning optimal policies through gradient ascent to maximize expected cumulative rewards.",
        "origins": "In 1999, Williams proposed the REINFORCE algorithm. In 2016, DeepMind's AlphaGo brought policy gradient methods to new heights.",
        "applications": ["机器人控制", "游戏AI", "自动驾驶", "推荐系统"]
    },
    
    # ========== Graph Neural Networks ==========
    {
        "name": "Graph Neural Network",
        "english_name": "Graph Neural Network (GNN)",
        "category": "Graph Machine Learning",
        "keywords": ["GNN", "图神经网络", "消息传递", "图卷积", "图嵌入"],
        "difficulty": "advanced",
        "year": 2009,
        "description": "Graph Neural Network is a class of neural networks specialized for processing graph-structured data, learning graph representations through message passing mechanisms to aggregate information between nodes.",
        "origins": "In 2009, Scarselli et al. proposed the GNN framework. In 2016, Kipf and Welling proposed GCN, promoting the rapid development of graph neural networks.",
        "applications": ["社交网络分析", "分子性质预测", "推荐系统", "知识图谱"]
    },
    {
        "name": "Graph Attention Network",
        "english_name": "Graph Attention Network (GAT)",
        "category": "Graph Machine Learning",
        "keywords": ["GAT", "图注意力", "注意力机制", "图神经网络", "节点分类"],
        "difficulty": "advanced",
        "year": 2018,
        "description": "Graph Attention Network introduces attention mechanisms into graph neural networks, achieving adaptive information aggregation by learning importance weights of neighboring nodes.",
        "origins": "In 2018, Veličković et al. published the GAT paper, proposing the use of attention mechanisms to replace fixed graph convolution operations.",
        "applications": ["节点分类", "链接预测", "分子性质预测", "交通预测"]
    },
    
    # ========== Contrastive Learning ==========
    {
        "name": "Contrastive Learning",
        "english_name": "Contrastive Learning",
        "category": "Self-supervised Learning",
        "keywords": ["对比学习", "Contrastive Learning", "SimCLR", "MoCo", "实例判别", "数据增强"],
        "difficulty": "advanced",
        "year": 2016,
        "description": "Contrastive Learning is a self-supervised learning method that learns effective representations of data by pulling similar samples closer and pushing dissimilar samples apart, representing important technology in modern computer vision.",
        "origins": "In 2016, Hadsell et al. proposed the contrastive learning idea of instance discrimination. In 2020, SimCLR and MoCo sparked an explosion in contrastive learning.",
        "applications": ["图像表示学习", "无监督预训练", "下游任务迁移", "视频理解"]
    },
    {
        "name": "SimCLR",
        "english_name": "Simple Framework for Contrastive Learning of Visual Representations (SimCLR)",
        "category": "Self-supervised Learning",
        "keywords": ["SimCLR", "对比学习", "InfoNCE损失", "数据增强", "表示学习"],
        "difficulty": "advanced",
        "year": 2020,
        "description": "SimCLR is a simple contrastive learning framework that learns visual representations by maximizing agreement between different augmented views of the same image.",
        "origins": "In 2020, Google Research published the SimCLR paper, systematically studying various components of contrastive learning and proposing important design principles.",
        "applications": ["图像预训练", "特征提取", "迁移学习", "半监督学习"]
    }
]


def get_all_algorithms():
    """Get all algorithm list"""
    return ALGORITHMS


def get_algorithm_by_name(name):
    """Get algorithm information by name"""
    name_lower = name.lower()
    for algorithm in ALGORITHMS:
        if (algorithm["name"].lower() == name_lower or 
            algorithm["english_name"].lower().replace(" ", "_").replace("-", "_") == name_lower.replace(" ", "_").replace("-", "_") or
            any(keyword.lower() == name_lower for keyword in algorithm["keywords"])):
            return algorithm
    return None


def get_algorithms_by_category(category):
    """Get algorithm list by category"""
    return [algo for algo in ALGORITHMS if algo["category"] == category]


def get_all_categories():
    """Get all categories"""
    return list(set(algo["category"] for algo in ALGORITHMS))


def get_algorithm_names():
    """Get all algorithm names list"""
    return [algo["name"] for algo in ALGORITHMS]


def get_random_algorithm(exclude=None):
    """Randomly get one algorithm (optionally exclude specific algorithm)"""
    import random
    available = [algo for algo in ALGORITHMS if algo["name"] != exclude]
    return random.choice(available)


def get_today_algorithm():
    """Get today's algorithm by date (ensures different algorithm each day)"""
    import datetime
    day_of_year = datetime.datetime.now().timetuple().tm_yday
    index = (day_of_year - 1) % len(ALGORITHMS)
    return ALGORITHMS[index]
