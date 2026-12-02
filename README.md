# 冷链库房温度与离线告警回放系统

用于向冷库运维人员演示监测方案。输入带时间戳的温度记录，分别重建持续超温、恢复正常和设备离线事件，让客户用同一段数据核对告警何时产生和解除。

## 回放冷库超温及离线告警

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/cold-chain-alert-response
python coldroom_acceptance.py
```

离线回放 6 次模拟采样，首次升温在 30 秒内回落，未触发告警。第二次从第 60 秒持续超温，第 180 秒报警，210 秒恢复，390 秒记录离线。

## 实现与文档

- [查看核心源码 · coldroom_acceptance.py](project-extensions/cold-chain-alert-response/coldroom_acceptance.py)
- [设备协议接入](transport) · [告警规则引擎](rule-engine) · [运维控制台](ui-ngx)
- [接口、输入格式与示例](project-extensions/cold-chain-alert-response/IMPLEMENTATION.md)

## 开源组件与许可

ThingsBoard 提供设备遥测和规则引擎。 [ThingsBoard 固定版本](https://github.com/thingsboard/thingsboard/tree/490482cdd140267b265c765c182aa0ef200b11bc) · [构建文档](README.upstream.md) · [许可说明](LICENSE)
