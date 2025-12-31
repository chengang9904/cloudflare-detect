# Cloudflare 检测工具

一个简单易用的 Python 脚本，用于检测网站是否使用 Cloudflare 服务。

## 功能特性

- ✅ 检查 HTTP 响应头中的 Cloudflare 标识
- ✅ 验证 IP 地址是否属于 Cloudflare 网络
- ✅ 支持交互式输入多个域名
- ✅ 清晰的结果展示

## 检测原理

脚本通过以下两种方式检测网站是否使用 Cloudflare：

1. **HTTP 响应头检测**：检查以下特征头部
   - `cf-ray`
   - `cf-cache-status`
   - `cf-request-id`
   - `server: cloudflare`
   - 等其他 Cloudflare 特征头

2. **IP 地址检测**：检查域名解析的 IP 是否属于 Cloudflare 的 IP 地址段

## 安装依赖

```bash
pip install -r requirements.txt
```

或者直接安装：

```bash
pip install requests
```

## 使用方法

### 交互式模式

```bash
python detect_cloudflare.py
```

然后按照提示输入域名即可。

### 使用示例

```
============================================================
🛡️  Cloudflare 检测工具
============================================================

请输入要检测的域名 (输入 'q' 退出): example.com

🔍 正在检测: example.com
============================================================

📋 检查 HTTP 响应头...

🌐 检查 IP 地址...

============================================================
📊 检测结果:
============================================================

✅ 发现 Cloudflare 响应头:
   • cf-ray: 123456789abcdef
   • cf-cache-status: HIT
   • server: cloudflare

🔢 解析的 IP 地址: 104.21.12.34
   ✅ IP 地址属于 Cloudflare 网络

============================================================
🎯 结论: 该网站 **正在使用 Cloudflare** 服务 ✅
============================================================
```

## 作为模块使用

你也可以在其他 Python 脚本中导入使用：

```python
from detect_cloudflare import CloudflareDetector

detector = CloudflareDetector()
result = detector.detect("example.com")

if result:
    print("网站使用了 Cloudflare")
else:
    print("网站未使用 Cloudflare")
```

## 注意事项

- 某些网站可能阻止脚本访问，导致检测失败
- 检测结果仅供参考，不保证 100% 准确
- 需要网络连接才能进行检测

## 许可证

MIT License
