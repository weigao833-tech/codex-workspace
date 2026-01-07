import sys
import datetime
import platform


def codex_system_check():
    # 1. 个性化问候 (根据你截图上的名字)
    user_name = "高伟"
    print(f"{'='*10} {user_name} 的 Codex 测试报告 {'='*10}")

    # 2. 检查时间
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[1] 当前系统时间: {current_time}")

    # 3. 检查 Python 版本
    print(f"[2] Python 版本: {sys.version.split()[0]} ({platform.system()})")

    # 4. 简单的逻辑运算测试
    numbers = [1, 2, 3, 4, 5]
    total = sum(numbers)
    print(f"[3] 运算测试 (1到5求和): {total}")

    # 5. 尝试导入 requests 检查库是否可用 (对应你截图里的 update pip)
    try:
        import requests
        print("[4] Requests 库: ✅ 已安装")
    except ImportError:
        print("[4] Requests 库: ❌ 未找到 (可能需要 pip install requests)")

    print(f"{'='*36}")
    print(">>> 代码运行成功，系统状态良好！")


if __name__ == "__main__":
    codex_system_check()
