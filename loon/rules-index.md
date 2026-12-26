# Loon 远程规则清单

按顺序导入，顺序即优先级。

| 顺序 | 名称 | 策略 | 链接 |
|---|---|---|---|
| 1 | my-rules.list（个人规则） | DIRECT | https://raw.githubusercontent.com/iceloX/loon-self-config/main/loon/my-rules.list |
| 2 | apple_update.list | REJECT | https://raw.githubusercontent.com/fmz200/wool_scripts/main/Loon/rule/apple_update.list |
| 3 | Douyin.list | 日本节点组 | https://github.com/fmz200/wool_scripts/raw/main/Loon/rule/Douyin.list |
| 4 | Hijacking.list | REJECT | https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Hijacking/Hijacking.list |
| 5 | Privacy.list | REJECT | https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Privacy/Privacy.list |
| 6 | Advertising.list | REJECT | https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Advertising/Advertising.list |
| 7 | 秋风去广告 | REJECT | （待补全链接） |
| 8 | YouTube | YouTube策略组 | （待补全链接） |
| 9 | Telegram | Available | （待补全链接） |
| 10 | China.list | DIRECT | https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/China/China.list |

注：China.list 必须放在广告规则之后、FINAL 之前。FINAL,Available。
