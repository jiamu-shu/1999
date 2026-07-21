from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

# 1. 加载文档 (假设你的文本文件在 ./data/ 目录下)
loader = TextLoader("./data/your_game_story.txt") # 也支持 PDF 等
documents = loader.load()

# 2. 分割文本
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,  # 每块最大长度（字符数）
    chunk_overlap=200 # 块与块之间的重叠长度，保持上下文连贯
)
docs = text_splitter.split_documents(documents)
