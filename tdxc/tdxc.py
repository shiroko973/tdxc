#!/usr/bin/env python3

# This module is originally from https://github.com/shiroko973/tdxc
# Modified versions must keep this notice.

print("")

import sys
import os
import ctypes

try:
    import text_discoloration as tdc
except ImportError:
    print("\033[91m依赖缺失：请先安装 text-discoloration\033[0m")
    print("\033[93m安装命令：pip install text-discoloration\033[0m")
    sys.exit(1)


def enable_windows_ansi():
    """Windows 开启ANSI颜色支持"""
    if sys.platform == "win32":
        kernel32 = ctypes.windll.kernel32
        handle = kernel32.GetStdHandle(-11)
        mode = ctypes.c_uint()
        kernel32.GetConsoleMode(handle, ctypes.byref(mode))
        mode.value |= 0x0004 | 0x0008
        kernel32.SetConsoleMode(handle, mode)


def check_terminal_support():
    term_env = os.environ.get("TERM", "")
    support_list = ["xterm", "bash", "zsh", "sh", "tmux", "screen", "linux"]
    if sys.platform == "win32":
        return sys.stdout.isatty()
    return any(t in term_env for t in support_list) or sys.stdout.isatty()


def start_color():
    enable_windows_ansi()
    if not check_terminal_support():
        print(" 当前终端不支持ANSI变色，无法启用")
        return
    sys.stdout.write("\033[1;95m")
    sys.stdout.flush()
    tdc.success("TDXC 终端全局变色启动成功")


def stop_color():
    sys.stdout.write("\033[0m")
    sys.stdout.flush()
    tdc.error("TDXC 终端样式已恢复默认")


def show_help():
    print("""
          TDXC 终端变色工具         
使用命令：
tdxc --yes     开启全局终端变色
tdxc --close   关闭变色恢复原样
tdxc --help    查看帮助文档

适配系统：Windows / Linux / MacOS
兼容终端：bash zsh sh dash tmux
""")


def main():
    if len(sys.argv) != 2:
        show_help()
        return
    param = sys.argv[1].strip().lower()
    if param == "--yes":
        start_color()
    elif param == "--close":
        stop_color()
    elif param == "--help":
        show_help()
    else:
        tdc.warn("未知指令，请执行 tdxc --help 获取使用方法")


if __name__ == "__main__":
    main()
