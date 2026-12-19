# 本地视频配音与字幕 · CosyVoice

Windows 命令行工具。项目内已装好本机 CPU 版环境，不需要再下载模型。读取视频的第一条视频流及第一条音轨，保留输入，默认在 `results/日期-时间-微秒/` 新建一次结果。路径有空格时用引号。推理时只用本地模型，不需要 API 密钥；请使用有权处理的素材。

## 运行

在 PowerShell 进入 `D:\竞赛\tools\video-dub`。`run.ps1` 默认读取现有 Codex Python 3.12；也可先将 `$env:VIDEO_DUB_PYTHON` 指向兼容 Python 3.12 的绝对路径。普通 PATH 中的 Python 3.14 与本机已安装的推理库不兼容。完整参数：`./run.ps1 --help`。

```powershell
cd 'D:\竞赛\tools\video-dub'
# 本机可直接跑的两人交替说话示例。识别后依时间顺序分配 S1、S2，交换两种音色。
.\run.ps1 '.\results\示例输入.mp4' --denoise --prompt '简体中文，算法实验室、跳过关卡、补学、证书。' --map-voice 'S1=中文男' --map-voice 'S2=中文女' --labels --mix replace --sub soft

# 自己的视频：建议先只识别，检查时间轴后再合成。替换下方示意路径。
.\run.ps1 'D:\竞赛\输入.mp4' --language zh --denoise --captions-only
.\run.ps1 'D:\竞赛\输入.mp4' --script '.\results\上次的目录\timeline.json' --language zh --sub burn --style 自然 --strict

# 中文讲稿转英文，保留低音量背景，生成淡金色硬字幕
.\run.ps1 '.\results\示例输入.mp4' --script example.json --language zh --target en --mix overlay --bed -19 --sub burn --labels --size 65 --color FFE788
```

**没有对白的视频**（如本地七分钟配乐版）：工具不会理解画面并自动撰写旁白。按 `example.json` 写完整计时讲稿后，用 `--script 讲稿.json --language zh --mix overlay --bed -10 --sub burn`。提供讲稿会跳过识别和角色聚类，适用于无音轨视频。`example.json` 只有两句，用于演示结构，不是七分钟旁白。

## 如何控制配音

| 参数 | 行为 |
| --- | --- |
| `--language auto/zh/en/ja/ko/yue`、`--target zh/en` | 识别默认自动判别整条素材的主语言；讲稿默认中文。默认不翻译。离线翻译为中英双向，不支持的语对直接说明；日、韩、粤语可提供对应语言文本及音色。翻译后复用原句时间窗，人工校对术语、数字及长度。 |
| `--asr small/tiny`、`--prompt '简体中文，寻路、补学、证书。'` | small 默认。提示用于关键词消歧，不能替代校对。`--denoise` 对识别用单声道副本做高通与频域降噪，不改变原视频。`--vad 0.55` 越大越保守，`--pause 0.47` 指断句停顿秒数。|
| `--speakers auto` 或 `--speakers 2`、`--cluster 0.51` | CAMPPlus 按语句提取声学特征，平均连接聚类；阈值调大更易合并。单人用 `--speakers 1`。角色按首次出现编号，不识别真实身份或性别。短句、串音、同句换人易错；不会自动分离同时讲话的声源。可在 JSON 中拆句并指定同一时间段的不同人。|
| `--voice 中文女`、`--map-voice S2=中文男` | 可用预置：中文女、中文男、英文女、英文男、日语男、韩语女、粤语女。逐句 `voice` 优先，其次是角色映射、统一音色、语言默认轮换；超出音色数量可能复用。不克隆原说话人。|
| `--style 温柔` | 可选自然、温柔、活泼、疑问、严肃、悲伤或英文描述。按句 `style` 覆盖全局设置。未设置时参考标点、语尾和相对响度，不能保证复现原情绪。使用英文控制提示以减少指令被朗读的风险。|
| `--speed 1.1`、`--max-tempo 1.65 --strict` | 语速范围 0.5–2；逐句 `speed` 与全局相乘。默认跟随时间窗，过短则留空，不无限拉长。过长时优先完整放入原时间窗，不平移后续句子；默认超限警告，严格模式停止供改稿。语速变化会影响自然度。只对齐语句起止，不修改人脸或做音素级唇形重建。|
| `--mix replace/overlay`、`--gain 0`、`--bed -12` | 默认替换整条原声，包括音乐。叠加时原轨会按 `--bed` 衰减，配音出现时进一步压低；`--gain` 调整成片配音增益，单位 dB。含人声的原轨仍可能有双声，不是人声分离。|
| `--format mp4/mkv`、`--sub external/soft/burn` | 独立字幕始终保存。软字幕 MP4 用 mov_text，播放器决定样式；MKV 用 ASS。硬字幕用 libass，必须重编码；其余默认复制视频流，原编码与容器不兼容时加 `--reencode`。|
| `--font 'Microsoft YaHei' --size 52 --color FFFFFF --position 2 --width 54 --labels` | ASS 和硬字幕样式基于 1920×1080 设计坐标。位置 2/5/8 为下/中/上；颜色 RRGGBB；行宽汉字计 2；标记角色可选。|
| `--out 路径`、`--threads 6` | 必须是当前工作区内不存在的新目录。CPU 合成可能慢于实时，先试短片。音频按全片载入，长片注意内存。|

## 对照与交付物

- `source.json` 是原文，`timeline.json` 为将要配音的文本，时间为从视频首帧起算的绝对秒数。修改后可用 `--script` 再生成。提供已翻译的时间轴时，`--language` 应设为该文本的语言，不要重复翻译。也支持 UTF-8 SRT，含角色时建议用 JSON，避免把名字当台词。
- `captions.srt`、`captions.vtt`、`captions.ass` 共用同一时间轴。`--captions-only` 只交付时间轴、字幕和报告。
- `aligned.json` 记录实际音色、语气、变速倍数和 `spoken_end`（合成片段结束点）；`dub.wav` 为 24 kHz 单声道干声；`dubbed.mp4` 或 `dubbed.mkv` 为成片。`report.json` 记录语言、说话人、句数和警告。失败时可利用已保存的时间轴重试，请用新目录。

## 模块与复现

| 文件 | 职责 |
| --- | --- |
| `dub.py` / `run.ps1` | 参数、只读输入、新建输出、安全检查与分阶段调用。 |
| `speech.py` | Silero VAD、faster-whisper 词时间戳、分句、CAMPPlus 角色聚类和语气线索。 |
| `synthesis.py` | 本地 Marian 中英翻译、CosyVoice Instruct 音色与语气、按绝对采样点叠放。 |
| `media.py` | PyAV 读取时基，FFmpeg 降噪、移除首尾静音、分级 atempo、混音、限幅和封装。 |
| `captions.py` | 导入计时讲稿、边界校验、字幕换行和三种格式序列化。 |
| `runtime.py` / `setup_local.py` | 项目内的运行环境、依赖安装和模型 SHA-256 核对。 |

使用 [FunAudioLLM/CosyVoice](https://github.com/FunAudioLLM/CosyVoice) 的 `CosyVoice-300M-Instruct` 与 [Matcha-TTS](https://github.com/shivammehta25/Matcha-TTS)，提交号锁定在 `setup_local.py`；ASR 为 [faster-whisper](https://github.com/SYSTRAN/faster-whisper)。模型仓库及逐文件摘要见 `models.json`。`requirements.lock` 记录本机依赖版本，第三方代码和权重不纳入 Git。分发前分别确认各自许可。

```powershell
# 在本目录，使用上述本机 3.12 解释器；当前机器不需要重装
$py = "$env:USERPROFILE\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
& $py -X utf8 -B setup_local.py --verify
& $py -X utf8 -B -m unittest -v test_pipeline
# 只在全新 Windows x64 检出环境使用下面这条（需要网络，下载数 GB，无媒体上传）
# & $py -X utf8 -B setup_local.py
```

本机已实测：两句合成对白自动识别、分角色、换声、MP4 软字幕；同一内容的计时讲稿翻译成英文、叠加与硬字幕；另测静音拒绝、音轨延迟、字幕时码、视频帧数与 MKV 封装。样本为合成语音和纯色画面，不等于真实多人访谈、人脸口型或外语发音的人工验收。全新安装脚本未在第二台机器复装。
