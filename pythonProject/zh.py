from PyQt5.QtCore import QUrl
from PyQt5.QtWidgets import QApplication, QWidget, QFileDialog
from one import Ui_Form  # 导入生成的 UI 类
import sys
import shiyan

class MyWindow(QWidget, Ui_Form):
    def __init__(self):
        super(MyWindow, self).__init__()
        self.setupUi(self)  # 设置界面
        self.retranslateUi(self)

    def returnText(self):
        txt = self.shuru.toPlainText()  # 获取输入框中的文本
        return txt

    def xunlian(self):
        # 这里处理按钮点击的逻辑
        print("开始训练按钮被点击！")
        # 你可以在这里添加实际的训练操作代码
        new_poem = self.returnText()  # 获取输入框文本

        print(f"输入的文本是: {new_poem}")
        predicted_tags = shiyan.predict_tags(new_poem)

        # 将预测标签转换为字符串，并显示在结果框
        result = ", ".join(predicted_tags[0]) if predicted_tags else "未能预测标签"
        self.taskResult.setText(result)

    def openzhibiao(self):
        print("读取文件")
        try:
            with open('classification_report.txt', 'r', encoding='utf-8') as f:
                content = f.read()
                self.pjzbResult.setText(content)
        except FileNotFoundError:
            self.pjzbResult.setPlainText("未找到报告文件。请确保文件存在。")
        except Exception as e:
            self.pjzbResult.setPlainText(f"读取文件时发生错误: {e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec_())
