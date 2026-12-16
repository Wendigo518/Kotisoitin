Kotisoitin 3.1.1    •    简体中文
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   网络
先连接音频设备。让手机和电脑接入同一个可信的家庭网络。如有提示，请选择电脑的 IPv4 地址。局域网内其他设备无需密码即可控制播放。
请将整个 ZIP 解压到可写文件夹，然后运行 Kotisoitin.exe。

02   防火墙   /   重新检查
打开 Windows 安全中心 → 防火墙和网络保护 → 允许应用通过防火墙 → 更改设置 → 允许其他应用。选择本文件夹内的 app\python.exe，仅勾选专用网络。保持防火墙开启，无需在路由器上转发端口。

在手机上刷新设备列表并选择 Kotisoitin。✓ 表示过去 120 秒内收到了请求。仅凭规则无法确认连接。若无法连接，请检查网络配置文件、应用路径和访客网络隔离设置。

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

防火墙 → 重新检查
在手机浏览器中打开下方地址。Kotisoitin OK 仅确认 TCP 连接。请搜索设备以测试 UDP。检查不会更改设置。
防火墙 → http://<PC IPv4>:49154/test

03   播放   /   暂停   /   停止
允许手机上的 UPnP 应用访问音乐和本地网络。选择 Kotisoitin 为播放设备，播放手机上的本地歌曲。同一部手机通过 HTTP 提供文件并管理队列。不支持拖动进度。无缝切歌需要采样率一致且提前发送下一首。

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   音频设备   /   默认设备   /   共享
切换设备前先停止播放。从低音量开始。共享模式下 Windows 可能重新采样。独占模式请求立体声源的原始采样率。若失败，请关闭其他播放器或使用共享模式。

WASAPI Exclusive → 2 ch
⚠ 请先调低功放音量。数字输出将固定为 100%，重启后仍然有效。是否继续？

停止 → 音频设备 → WASAPI Exclusive → 是 → 播放

05   测试音   /   缓冲   /   音频中断
440 Hz · 12 s · 共享
滑块调节共享模式音量。测试音会替换当前歌曲，无需手机。缓冲显示剩余秒数，计数器显示缓冲耗尽和驱动中断次数。如果只有串流卡顿，请检查 Wi-Fi。

06   语言   /   自动   /   主题   /   全屏
在窗口内选择语言和主题。自动模式优先使用 Windows 语言，不支持时使用英语。分析器显示频谱。封面、标题和时间轴取决于元数据。双击空白处进入全屏，双击任意位置返回。

主题 → 绿色 / 红色 / 黄色
频谱 (20 Hz – 20 kHz) / 关闭
F11 → 全屏   •   Esc ↩

07   隐藏   /   显示播放器   /   退出   /   随 Windows 启动
最小化后播放器隐藏在时钟旁。单击图标恢复，右键单击可控制播放和退出。X 关闭程序。启用自动启动会为当前用户添加 Windows 启动项。移动或删除前请先取消。

08   settings.json   /   Vianhaku.cmd   /   帮助
设置、本地 IP 和设备名称保存在程序文件夹内。退出并重命名 settings.json 可重置。仅分享原始 ZIP。启动失败时运行 Vianhaku.cmd 并检查文件。分享错误信息前请遮盖地址和个人路径。

帮助 → docs/readme_zh.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   播放 / 暂停
