#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cloudflare 检测脚本
用于检测指定域名是否使用了 Cloudflare 服务
"""

import requests
import socket
import ipaddress
from urllib.parse import urlparse


class CloudflareDetector:
    """Cloudflare 检测器"""
    
    # Cloudflare 的标识性响应头
    CLOUDFLARE_HEADERS = [
        'cf-ray',
        'cf-cache-status',
        'cf-request-id',
        '__cfduid',
        'cf-bgj',
        'cf-polished',
        'cf-edge-cache'
    ]
    
    # Cloudflare 的 IPv4 地址段（部分常用段）
    CLOUDFLARE_IP_RANGES = [
        '173.245.48.0/20',
        '103.21.244.0/22',
        '103.22.200.0/22',
        '103.31.4.0/22',
        '141.101.64.0/18',
        '108.162.192.0/18',
        '190.93.240.0/20',
        '188.114.96.0/20',
        '197.234.240.0/22',
        '198.41.128.0/17',
        '162.158.0.0/15',
        '104.16.0.0/13',
        '104.24.0.0/14',
        '172.64.0.0/13',
        '131.0.72.0/22'
    ]
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def normalize_url(self, domain):
        """标准化 URL"""
        if not domain.startswith(('http://', 'https://')):
            domain = 'https://' + domain
        return domain
    
    def check_headers(self, url):
        """检查 HTTP 响应头中是否包含 Cloudflare 标识"""
        try:
            response = self.session.get(url, timeout=10, allow_redirects=True)
            headers = {k.lower(): v for k, v in response.headers.items()}
            
            # 检查 Cloudflare 特征头
            cf_headers_found = []
            for header in self.CLOUDFLARE_HEADERS:
                if header.lower() in headers:
                    cf_headers_found.append(f"{header}: {headers[header.lower()]}")
            
            # 检查 Server 头
            server = headers.get('server', '').lower()
            if 'cloudflare' in server:
                cf_headers_found.append(f"server: {headers.get('server')}")
            
            return cf_headers_found
        except requests.RequestException as e:
            print(f"⚠️  请求失败: {e}")
            return []
    
    def check_ip(self, domain):
        """检查域名解析的 IP 是否属于 Cloudflare"""
        try:
            # 获取域名
            parsed = urlparse(domain)
            hostname = parsed.netloc if parsed.netloc else parsed.path
            
            # 解析 IP
            ip_address = socket.gethostbyname(hostname)
            ip_obj = ipaddress.ip_address(ip_address)
            
            # 检查是否在 Cloudflare IP 段
            for ip_range in self.CLOUDFLARE_IP_RANGES:
                if ip_obj in ipaddress.ip_network(ip_range):
                    return ip_address, True
            
            return ip_address, False
        except (socket.gaierror, ValueError) as e:
            print(f"⚠️  DNS 解析失败: {e}")
            return None, False
    
    def detect(self, domain):
        """综合检测域名是否使用 Cloudflare"""
        print(f"\n🔍 正在检测: {domain}")
        print("=" * 60)
        
        url = self.normalize_url(domain)
        
        # 检查响应头
        print("\n📋 检查 HTTP 响应头...")
        cf_headers = self.check_headers(url)
        
        # 检查 IP 地址
        print("\n🌐 检查 IP 地址...")
        ip_address, is_cf_ip = self.check_ip(url)
        
        # 综合判断
        print("\n" + "=" * 60)
        print("📊 检测结果:")
        print("=" * 60)
        
        uses_cloudflare = False
        
        if cf_headers:
            uses_cloudflare = True
            print("\n✅ 发现 Cloudflare 响应头:")
            for header in cf_headers:
                print(f"   • {header}")
        else:
            print("\n❌ 未发现 Cloudflare 响应头")
        
        if ip_address:
            print(f"\n🔢 解析的 IP 地址: {ip_address}")
            if is_cf_ip:
                uses_cloudflare = True
                print("   ✅ IP 地址属于 Cloudflare 网络")
            else:
                print("   ❌ IP 地址不属于 Cloudflare 网络")
        
        # 最终结论
        print("\n" + "=" * 60)
        if uses_cloudflare:
            print("🎯 结论: 该网站 **正在使用 Cloudflare** 服务 ✅")
        else:
            print("🎯 结论: 该网站 **未使用 Cloudflare** 服务 ❌")
        print("=" * 60 + "\n")
        
        return uses_cloudflare


def main():
    """主函数"""
    print("=" * 60)
    print("🛡️  Cloudflare 检测工具")
    print("=" * 60)
    
    detector = CloudflareDetector()
    
    while True:
        try:
            domain = input("\n请输入要检测的域名 (输入 'q' 退出): ").strip()
            
            if domain.lower() in ['q', 'quit', 'exit']:
                print("\n👋 感谢使用，再见！")
                break
            
            if not domain:
                print("❌ 域名不能为空，请重新输入")
                continue
            
            detector.detect(domain)
            
        except KeyboardInterrupt:
            print("\n\n👋 程序已退出")
            break
        except Exception as e:
            print(f"\n❌ 发生错误: {e}")


if __name__ == "__main__":
    main()
