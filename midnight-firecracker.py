import time
import os
import sys
import winsound
from datetime import datetime, timedelta


def get_resource_path(relative_path):
    """获取打包后的资源文件路径（兼容 PyInstaller 和 Nuitka）"""
    if hasattr(sys, '_MEIPASS'):  # PyInstaller 临时目录
        return os.path.join(sys._MEIPASS, relative_path)
    elif hasattr(sys, 'frozen') and hasattr(sys, '_MEIPASS'):  # 其他情况
        return os.path.join(sys._MEIPASS, relative_path)
    else:
        # 开发环境：脚本所在目录
        return os.path.join(os.path.dirname(__file__), relative_path)


def main():
    audio_file = "39ac96408dcf24ab921b4d30fd90662a_raw.wav"
    audio_path = get_resource_path(audio_file)

    if not os.path.exists(audio_path):
        print(f"错误：找不到音频文件 {audio_path}")
        input("按回车键退出...")
        return

    print(f"音频文件路径：{audio_path}")

    # 计算到下一个午夜的秒数
    now = datetime.now()
    midnight = datetime(now.year, now.month, now.day) + timedelta(days=1)
    wait_seconds = (midnight - now).total_seconds()

    print(f"当前时间：{now.strftime('%H:%M:%S')}")
    print(f"目标时间：{midnight.strftime('%Y-%m-%d %H:%M:%S')}")
    print(
        f"还需等待 {int(wait_seconds // 3600)} 小时 {int((wait_seconds % 3600) // 60)} 分钟 {int(wait_seconds % 60)} 秒"
    )

    # 使用倒计时变量，每秒递减
    remaining = int(wait_seconds)  # 整数部分（秒）
    fractional = wait_seconds - remaining  # 小数部分

    # 先等待小数部分，使剩余时间为整秒
    if fractional > 0:
        print(f"\r等待 {fractional:.2f} 秒后开始整秒倒计时...", end='')
        time.sleep(fractional)

    # 整秒倒计时
    while remaining > 0:
        mins, secs = divmod(remaining, 60)
        hours, mins = divmod(mins, 60)
        if hours > 0:
            print(f"\r还剩 {hours} 小时 {mins} 分 {secs} 秒", end='')
        else:
            print(f"\r还剩 {mins} 分 {secs} 秒", end='')
        time.sleep(1)
        remaining -= 1

    print("\n时间到！开始播放音频...")

    for i in range(3):
        print(f"播放第 {i + 1} 次...")
        try:
            # 使用 winsound 同步播放 WAV 文件
            winsound.PlaySound(audio_path, winsound.SND_FILENAME | winsound.SND_SYNC)
        except Exception as e:
            print(f"播放失败：{e}")
            break
        if i < 2:
            time.sleep(1)  # 播放间隔

    print("播放完成，程序退出。")
    # 如需暂停查看结果，可取消下一行注释
    # input("按回车键退出...")


if __name__ == "__main__":
    main()
