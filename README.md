# 冷链库房温度与离线告警回放系统

用于向冷库运维人员演示监测方案。输入带时间戳的温度记录，分别重建持续超温、恢复正常和设备离线事件，让客户用同一段数据核对告警何时产生和解除。

## 系统源码

系统采用 [thingsboard](https://github.com/thingsboard/thingsboard/tree/490482cdd140267b265c765c182aa0ef200b11bc) 的源码快照，点击下列目录或文件即可查看实现。

- [设备协议接入](transport)
- [告警规则引擎](rule-engine)
- [运维控制台](ui-ngx)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `coldroom_acceptance.py`](project-extensions/cold-chain-alert-response/coldroom_acceptance.py)**

[扩展说明、输入样例及运行步骤](project-extensions/cold-chain-alert-response/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/cold-chain-alert-response`。

原工程的 GitHub Actions 配置保存在 `.github/upstream-workflows/`，可在本地查阅。

