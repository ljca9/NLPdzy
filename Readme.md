# 基于朴素贝叶斯的古诗词意境分析

## 项目简介
本项目旨在对中国古典诗词（以《全唐诗》数据集为基础）进行意境和情感分析。通过自然语言处理（NLP）技术，将诗句文本转换为机器可理解的特征向量，并利用朴素贝叶斯分类器结合 One-vs-Rest（OvR）策略进行多标签情感分类。该系统能够自动预测诗句对应的情感标签，如“愉快”、“忧伤”、“思乡”等，为文学研究、诗词创作及教育提供辅助工具。

项目核心目标：
- 对古诗词进行多标签情感分类
- 自动提取诗词意境特征
- 提供可量化的分析结果（精度、召回率、F1 分数）
- 支持可视化和进一步研究应用

---

## 技术栈与工具
| 类别 | 技术/工具 | 版本/说明 |
|------|-----------|-----------|
| 编程语言 | Python | 3.10+ |
| NLP工具 | jieba | 中文分词 |
| NLP工具 | SnowNLP | 情感分析辅助 |
| 机器学习 | scikit-learn | MultinomialNB, OneVsRestClassifier |
| 数据处理 | pandas | 数据清洗与处理 |
| 数据存储 | CSV | 输入与分析结果保存 |
| 辅助工具 | VSCode / PyCharm | 开发环境 |
| 可选工具 | matplotlib / seaborn | 数据可视化 |

---

## 功能模块

| 模块 | 功能描述 | 主要文件 |
|------|----------|-----------|
| 数据预处理 | 处理空值、无意义字符、重复数据，标准化文本 | `zs1.py` |
| 中文分词 | 使用 jieba 将诗句文本切分为词语列表 | `zs1.py` |
| 情感标签生成 | 使用自定义情感字典（dict.txt）和 SnowNLP 对诗句打标签并计算情绪值 | `zs1.py` |
| 特征提取 | CountVectorizer 生成词袋特征向量 | `shiyan.py` |
| 模型训练 | 使用 MultinomialNB 进行多标签分类，采用 One-vs-Rest 策略 | `shiyan.py` |
| 模型评估 | 精度、召回率、F1 分数评估多标签分类性能 | `shiyan.py` |
| 前端展示 | 可视化界面展示诗词分类结果 | `one.py` |
| 实验执行 | 主流程整合数据处理、模型训练和预测 | `zh.py` |

---
## 安装与运行指南

### 1. 创建虚拟环境
```bash
# 创建虚拟环境
python -m venv poetry_env

# 激活虚拟环境
# Windows
poetry_env\Scripts\activate
# macOS / Linux
source poetry_env/bin/activate

# 安装依赖
pip install -r requirements.txt

requirements.txt 示例：

pandas
jieba
snownlp
scikit-learn
matplotlib
seaborn
2. 数据准备

下载《全唐诗》数据集，格式为 CSV：

Title, Author, Poetry_Text

将情感字典 dict.txt 放置在项目目录。

3. 运行示例
# 数据预处理和分词
python zs1.py

# 特征提取与模型训练
python shiyan.py

# 主流程执行与结果生成
python zh.py

输出：

analyzed_poetry_results1.csv：包含诗句及对应意境标签和情绪值

控制台/界面显示预测结果及指标

数据集说明

数据来源：《全唐诗》

核心字段：

Title：诗名

Author：作者

Poetry_Text：诗句

数据处理流程：

填充空值

去除重复和非中文字符

中文分词

添加情感标签

使用示例
from zh import predict_poem_emotion

poem = "床前明月光，疑是地上霜"
result = predict_poem_emotion(poem)
print(result)

输出示例：

{'Tags': ['思乡', '诗意'], 'Sentiment': 0.78}
项目模块关系
数据处理 → 特征提取 → 模型训练 → 预测与展示

每个标签独立训练分类器，支持多标签输出

实验结果与分析

部分标签（如“思乡”、“诗意”）F1 分数较高，分类效果较好

少数标签（如“历史英雄”、“仙境”）样本偏少，模型表现不佳

实验发现：

数据集不平衡会影响多标签分类性能

情感字典覆盖有限可能导致部分分类错误
