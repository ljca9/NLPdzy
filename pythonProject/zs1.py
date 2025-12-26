import jieba
import pandas as pd
from snownlp import SnowNLP
from concurrent.futures import ProcessPoolExecutor

# 加载自定义意境标签词典
def load_tag_keywords(file_path):
    tag_keywords = {}
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line:
                    parts = line.split(',', 1)  # 分割一次，避免关键词中存在逗号
                    if len(parts) == 2:
                        tag = parts[0].strip()  # 标签
                        keywords_str = parts[1].strip().strip('"')  # 关键词部分，去掉双引号
                        keywords = set(keywords_str.split(', '))  # 使用逗号分割关键词并去重
                        tag_keywords[tag] = keywords
                    else:
                        print(f"警告: 行格式错误: {line}")
    except Exception as e:
        print(f"读取标签文件 {file_path} 时发生错误: {e}")
    return tag_keywords


# 加载古诗数据
def load_poetry_data(file_path):
    try:
        return pd.read_csv(file_path)
    except Exception as e:
        print(f"读取诗集文件 {file_path} 时发生错误: {e}")
        return pd.DataFrame()


# 分词函数
def segment_poetry(text):
    # 使用 jieba 对文本进行分词
    words = jieba.cut(text)
    # 将分词结果合并成字符串，词与词之间用空格分隔
    return ' '.join(words)


# 根据关键词进行意境分类
def classify_poetry_by_tags(poetry_text, tag_keywords):
    preprocessed_text = segment_poetry(poetry_text)

    tags = []
    for tag, keywords in tag_keywords.items():
        if any(keyword in preprocessed_text for keyword in keywords):
            tags.append(tag)
    return tags


# 使用 snownlp 进行情感分析
def sentiment_analysis(poetry_text):
    s = SnowNLP(poetry_text)
    return s.sentiments  # 返回的是情感值，0为负面，1为正面


# 保存分析结果到 CSV 文件
def save_results_to_csv(results, output_file):
    try:
        df = pd.DataFrame(results)
        df.to_csv(output_file, index=False, encoding='utf-8-sig')
        print(f"结果已保存到 {output_file}")
    except Exception as e:
        print(f"保存文件时发生错误: {e}")

# 单行数据处理
def analyze_single_poetry(row, tag_keywords):
    try:
        title1 = row['title']
        author1 = row['author']
        poetry_text1 = row['poetry']

        # 对 'title', 'author' 和 'poetry' 列进行分词
        title = segment_poetry(str(title1))
        author = segment_poetry(str(author1))
        poetry_text = segment_poetry(str(poetry_text1))

        tag=classify_poetry_by_tags(title,tag_keywords)

        tags = tag+classify_poetry_by_tags(poetry_text, tag_keywords)
        sentiment = sentiment_analysis(poetry_text)

        return {
            'title': title1,
            'author': author1,
            'poetry_text': poetry_text1,
            'tags': tags,
            'sentiment': sentiment
        }
    except Exception as e:
        print(f"处理诗句时发生错误: {e}")
        return None


# 并行分析古诗数据
def analyze_poetry_parallel(file_path_poetry, file_path_tags):
    poetry_data = load_poetry_data(file_path_poetry)
    tag_keywords = load_tag_keywords(file_path_tags)

    if poetry_data.empty:
        return []

    results = []
    with ProcessPoolExecutor() as executor:
        # 使用 ProcessPoolExecutor 来并行处理每行数据
        future_results = [executor.submit(analyze_single_poetry, row, tag_keywords) for _, row in
                          poetry_data.iterrows()]
        for future in future_results:
            result = future.result()
            if result:
                results.append(result)

    return results


# 添加 `if __name__ == '__main__'` 保护
if __name__ == '__main__':
    # 定义文件路径
    poetry_file = '全唐诗3.csv'  # 这里使用你自己的诗集 CSV 文件路径
    tag_file = 'dict.txt'  # 这里使用你自定义的标签文件路径
    output_file = 'analyzed_poetry_results1.csv'

    # 并行分析
    results = analyze_poetry_parallel(poetry_file, tag_file)

    # 打印前五条结果
    for result in results[:5]:
        print(result)
    # 将结果保存成文件
    save_results_to_csv(results, output_file)
