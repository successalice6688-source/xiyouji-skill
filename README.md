# 西游记 · 星河幻境

为 8–11 岁中文学习者设计的 Codex Skill。用普通话讲故事，用英文字幕帮助理解，从一句对白开始安排角色动作、镜头和声音。

![唐僧、观音、孙悟空、白龙马、猪八戒和沙悟净](assets/cast.png)

## 安装

在 PowerShell 中运行以下命令，然后重启 Codex。在 macOS 或 Linux 上，将目标目录改为 `~/.codex/skills/xiyouji`。

```powershell
git clone https://github.com/successalice6688-source/xiyouji-skill.git "$HOME/.codex/skills/xiyouji"
```

如果已安装同名技能，请先检查已有版本，保留自己的修改。

## 试一试

> 请用 $xiyouji 设计一段 30 秒的“五指山下师徒初遇”。先讨论分镜，列出每个镜头的时间、人物动作、普通话对白和英文字幕。暂时不要生成图片或视频。

打开[镜头表](references/shots.csv)，看第 12.46 秒的转折。悟空喊“看！”时指向山顶，唐僧顺着他的手指抬头。下一镜再切到登阶，让孩子先看懂两人的视线，再跟上故事。

> 请用 $xiyouji 把悟空指向山顶这一段画成四格分镜。悟空在左，唐僧在右。让孩子看清谁先发现了封印。

[技能指令](SKILL.md)和[系列设定](references/journey.md)可以直接阅读。仓库包含[角色图](assets/cast.png)和[背景图](assets/sky.png)。绘图、配音和视频生成取决于使用环境与服务授权，需自行提供相应工具和有权使用的音视频素材。

## 可选的成片检查

安装 Python 3 和 FFmpeg，在仓库根目录运行下列命令，替换片名和预期秒数。

```sh
python scripts/check_video.py story.mp4 --seconds 30 --sheet preview.jpg
```

脚本解码首条视频和音频流，核对时长（容差 0.1 秒），并输出 4 × 3 抽帧图。请使用新的输出文件名。对白、字幕和动作衔接还需要人工试听和观看。

## 许可

本仓库采用 [MIT 许可证](LICENSE)。
