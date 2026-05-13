import sys
from setuptools import setup, find_packages

# 安装时直接打印警告
print(
    "\n"
    "⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️\n"
    "  tdxc 已正式废弃\n"
    "\n"
    "  - 不再维护\n"
    "  - 不再更新\n"
    "  - 请勿在新项目中使用\n"
    "\n"
    "  任何使用行为后果自负\n"
    "⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️  ⚠️\n",
    file=sys.stderr,
)

setup(
    name="tdxc",
    version="1.0.4",
    author="shiroko",
    author_email="3207774253@qq.com",
    description="[已废弃] 全局终端ANSI变色工具",
    long_description="""
 tdxc 已正式废弃

此模块不再维护、不再更新、不接受任何 Issue 与 PR。

请勿安装或使用。

任何继续使用本模块的行为，后果自负。
""",
    long_description_content_type="text/markdown",
    packages=find_packages(),
    install_requires=[
        "text-discoloration>=2.0.0"
    ],
    entry_points={
        "console_scripts": [
            "tdxc = tdxc.tdxc:main"
        ]
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    license="MIT"
)