# MCCA

基于全新架构的 交错战线 CrossCore 小助手。图像技术 + 模拟控制，解放双手！  
由 [MaaFramework](https://github.com/MaaXYZ/MaaFramework) 强力驱动！

## 功能介绍

目前已有的功能：

1. 启动游戏
2. 每日免费礼包
3. 每日探索(只使用自然回复的燃料)
4. 模拟军演(只打第一个，次数耗尽为止)
5. 基建(换班+好友换抽)
6. 周本(支持第一关(45微晶)、第五关(120微晶)。需提前配好一队)
7. 领取奖励(邮箱+每日+通行证)
8. 关闭游戏

## 使用说明

下载地址：<https://github.com/MaaXYZ/MCCA/releases>
1. MuMu模拟器需要关闭模拟器设置中的“后台挂机时保活运行”
2. 运行过程MaaPiCli窗口出现红字是正常的
3. 模拟器不能有中文路径
4. 模拟器窗口大小要16:9，最好建议是使用720p分辨率
5. 运行卡住请将debug文件夹中的maa.log发出来，并附带出错时的游戏截图

### Windows

- 对于绝大部分用户，请下载 `MCCA-win-x86_64-vXXX.zip`
- 若确定自己的电脑是 arm 架构，请下载 `MCCA-win-aarch64-vXXX.zip`
- 解压后运行 `MaaPiCli.exe` 即可


### macOS

- 若使用 Intel 处理器，请下载 `MCCA-macos-x86_64-vXXX.zip`
- 若使用 M1, M2 等 arm 处理器，请下载 `MCCA-macos-aarch64-vXXX.zip`
- 使用方式：

  ```bash
  chmod a+x MaaPiCli
  ./MaaPiCli
  ```

### Linux

~~用 Linux 的大佬应该不需要我教~~

### Android (Shizuku / Root)

本项目支持通过 [MaaFwApp](https://github.com/Aliothmoon/MaaFwApp) 打包为 Android 原生 APK，直接使用 **Shizuku**（免 Root）或 **Root** 运行，无需连接电脑：

- 支持系统：Android 9.0 (API 28) 及以上
- 构建方式：前往本仓库 GitHub Actions 运行 **Android APK (Shizuku)** 工作流（或在推送至 `main` 后自动触发），从 Artifacts 下载对应架构的 APK：
  - 真机：`MCCA-android-arm64-v8a`
  - 电脑端 x86 模拟器：`MCCA-android-x86_64`
- 首次使用：
  1. 安装并启动 **Shizuku**（Android 11+ 可直接在手机端通过无线调试启动）
  2. 安装 APK，授予通知与电池白名单权限，在应用内选择 Shizuku（或 Root）授权
  3. 选择服务器（**台服 (繁體中文)** / **官服** / **B 服**），勾选任务即可开始
- **全面屏提示**：资源按 16:9 (`1280×720`) 设计；若手机屏幕为 20:9 等比例导致前台模式点位偏移，推荐使用应用内的 **后台虚拟屏模式 (720P)**。

### 服务器支持

- **台服 (繁體中文)**：包名 `com.gamebeans.gp.jczx`（内置 `ppocr_v3/zh_tw` 繁体 OCR 模型与繁中流程覆盖）
- **官服**：包名 `com.megagame.crosscore`
- **B 服**：包名 `com.megagame.crosscore.bilibili`

## 图形化界面

- 如果需要使用图形化界面，请下载 `MCCA-win-x86_64-with-gui-vXXX.zip`，目前只支持Windows
- 图形化界面需要.NET8运行库，请自行安装
- 解压后运行`MFAWPF.exe`即可
- 本GUI由社区大佬[SweetSmellFox](https://github.com/SweetSmellFox)编写，相关项目见[MFAWPF](https://github.com/SweetSmellFox/MFAWPF)

## 其他说明

- 添加 `-d` 参数可跳过交互直接运行任务，如 `./MaaPiCli.exe -d`
- 反馈问题请附上日志文件 `debug/maa.log`，谢谢！


## How to build

**如果你要编译源码才看这节，否则直接 [下载](https://github.com/MaaXYZ/MCCA/releases) 即可**

0. 完整克隆本项目及子项目

    ```bash
    git clone --recursive https://github.com/MaaXYZ/MCCA.git
    ```

1. 下载 MaaFramework 的 [Release 包](https://github.com/MaaXYZ/MaaFramework/releases)，解压到 `deps` 文件夹中
2. 安装

    ```python
    python ./install.py
    ```

生成的二进制及相关资源文件在 `install` 目录下

## 开发相关

- [MaaFramework 快速开始](https://github.com/MaaXYZ/MaaFramework/blob/main/docs/zh_cn/1.1-%E5%BF%AB%E9%80%9F%E5%BC%80%E5%A7%8B.md)

## Join us

- MCCA 交流群：950540737
- MaaFramework 开发交流 QQ 群: 595990173

## 鸣谢

本项目由 **[MaaFramework](https://github.com/MaaXYZ/MaaFramework)** 强力驱动！

