import pandas as pd
import jieba
import ast  # 更安全的 eval 替代方法
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.multiclass import OneVsRestClassifier
from sklearn.preprocessing import MultiLabelBinarizer

# 1. 加载数据
df = pd.read_csv('analyzed_poetry_results11.csv')

# 处理缺失值，确保 'poetry_text' 列没有 NaN
df['poetry_text'] = df['poetry_text'].fillna('')

# 2. 使用 jieba 进行分词
def jieba_tokenize(text):
    return list(jieba.cut(text))

# 3. 转化多标签标签为二进制格式
mlb = MultiLabelBinarizer()
# 使用 ast.literal_eval() 替代 eval() 更安全
y = mlb.fit_transform(df['tags'].apply(lambda x: ast.literal_eval(x)))  # 解析标签并转化为二进制矩阵

# 4. 文本特征提取
vectorizer = CountVectorizer(tokenizer=jieba_tokenize, stop_words=None)
X = vectorizer.fit_transform(df['poetry_text'])

# 5. 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 6. 训练模型：使用 OneVsRestClassifier 和 MultinomialNB
nb_model = MultinomialNB()
one_vs_rest_model = OneVsRestClassifier(nb_model)

# 训练
one_vs_rest_model.fit(X_train, y_train)

# 7. 预测结果
y_pred = one_vs_rest_model.predict(X_test)

# # 10. 示例：对新诗句进行情感分析
def predict_tags(poem_text):
    # 对输入的诗句进行分词并转化为特征
    X_new = vectorizer.transform([poem_text])
    # 预测标签
    y_new_pred = one_vs_rest_model.predict(X_new)
    tags = mlb.inverse_transform(y_new_pred)
    return tags

# 测试一个新的诗句
# new_poem = input("请输入诗句：")
# predicted_tags = predict_tags(new_poem)
#
# print(f"诗句: {new_poem}")
# print(f"预测标签: {predicted_tags}")
