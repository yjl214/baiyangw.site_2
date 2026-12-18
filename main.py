from flask import Flask, jsonify, render_template, send_from_directory, request
import os, time, requests, re

app = Flask(__name__)
START_TIME = time.time()

@app.route('/')
def home():
    title = '白杨的个人网站|Baiyang\'s Personal Site'
    main_desc = '欢迎来到白杨的个人网站！这里提供一些资源下载和一些信息。'
    footer_desc = '本页面和上述软件没有任何关系，也与Minecraft无关'
    buttons = [
        {'text': "下载Minecraft启动器", "cls": "mcld"},
        {'text': "KILL极域", "cls": "killjiyu"},
        {'text': "醒孟的生平", "cls": "xingmengrip"},
        {'text': "网站文件下载", "cls": "files"},
        {'text': "小天才文件下载", "cls": "xtcfiles"},
        {'text': "小天才打不开上面点我", "cls": "webview"},
        {'text': "我的GitHub主页", "cls": "github"},
        {'text': "我的B站主页", "cls": "bilibili"},
    ]
    links = {
        'bilibili': 'https://space.bilibili.com/3546377382529470',
        'github': 'https://github.com/yjl214',
        'xingmengrip': './xingmeng-R.I.P/',
        'killjiyu': './kill-jiyu/',
        'mcld': './mc-launcher-download/',
        'xtcfiles': 'https://pan.huang1111.cn/s/PazRXfm',
        'webview': 'https://yjl214.lanzn.com/iXdUw4bmdwdg',
        'h1': 'https://baiyangw.qzz.io/',
        'files': 'https://pan.huang1111.cn/s/j6dwnHy'
    }
    return render_template('menu.html',
                           title=title, 
                           main_desc=main_desc, 
                           footer_desc=footer_desc, 
                           buttons=buttons,
                           links_in=links)

@app.route('/kill-jiyu', strict_slashes=False)
def kill_jiyu():
    # 获取DzjsTrainer最新版本的下载链接
    dzjs_repo = "yunsjxh/Dzjs-Trainer"
    headers = {"User-Agent": "my-script", "Accept": "application/vnd.github+json"}
    dzjs_data = requests.get(f"https://api.github.com/repos/{dzjs_repo}/releases/latest", headers=headers).json()
    dzjs_url = next(a["browser_download_url"] for a in dzjs_data["assets"] if a["name"].endswith(".zip"))

    # 获取极域反控制下载链接
    u = ref = "https://wwiy.lanzouj.com/iZwTm1c819zc"
    s = requests.Session(); s.headers["User-Agent"] = "Mozilla/5.0"
    h = s.get(u).text
    m = re.search(r'<iframe[^>]+src="([^"]*/fn\?[^"]+)', h)
    if m: ref = urljoin(u, m.group(1)); h = s.get(ref).text
    r = re.search(r"action=downprocess&sign=([\w-]+)|var\s+(?:skdklds|ajaxdata)\s*=\s*'([\w-]+)'", h)
    sign = next((x for x in r.groups() if x), None) if r else None
    ajax = re.search(r"['\"]([^'\"]*ajaxm\.php[^'\"]*)['\"]", h)
    j = (s.post(urljoin(ref, ajax.group(1) if ajax else "/ajaxm.php"),
                data={"action": "downprocess", "sign": sign, "ves": 1},
                headers={"Referer": ref, "X-Requested-With": "XMLHttpRequest"}).json()
        if sign else {})
    fankongzhi_link = (j["dom"] + "/file/" + j["url"]) if j.get("zt") == 1 and j.get("dom") and j.get("url") else ""
    
    title = "KILL极域"
    main_desc = "极域破解相关工具下载，让你在信息课上自由"
    footer_desc = "本页面和上述软件没有任何关系，使用后果自负"
    buttons = [
        {"text": "下载JiYuTrainer（已停止更新）（首推）", "cls": "tra"},
        {"text": "下载DzjsTrainer（JiYuTrainer重制版）", "cls": "dzj"},
        {"text": "下载极域反控制", "cls": "txs"},
        {"text": "下载Astrum For Online Classroom","cls": "jys"},
        {"text": "返回主页", "cls": "back"},
        ]
    links = {
            'tra': 'https://github.com/imengyu/JiYuTrainer/releases/download/1.7.6/JiYuTrainer.exe',
            'dzj': dzjs_url,
            'txs': fankongzhi_link,
            'jys': r'https://gitee.com/gscceo/download/releases/download/v4.5.2/Astrum%20For%20Online%20Classroom%204.5.2.exe',
            'back': '../'
        }
    return render_template('menu.html', 
                           title=title, 
                           main_desc=main_desc, 
                           footer_desc=footer_desc, 
                           buttons=buttons, 
                           links_in=links)

@app.route('/mc-launcher-download', strict_slashes=False)
def mc_launcher_download():
    title = '下载Minecraft启动器'
    main_desc = '下载第三方Minecraft启动器'
    footer_desc = '本页面不附属于上述启动器的任何开发组织，与Mojang、Microsoft及Minecraft无关'
    buttons = [
        {'text': "下载PCL2", "cls": "pcl2"},
        {'text': "下载PCL CE", "cls": "pclce"},
        {'text': "下载HMCL", "cls": "hmcl"},
        {'text': "下载LauncherX", "cls": "laiuncherx"},
        {'text': "返回主页", "cls": "back"}
        ]
    links = {
        'pcl2': 'https://www.mczwlt.net/resource/6ejd6cyq',
        'pclce': 'https://www.mczwlt.net/resource/vtiqore4',
        'hmcl': 'https://www.mczwlt.net/resource/xoh6u70y',
        'laiuncherx': 'https://www.mczwlt.net/resource/1gg07pi2',
        'back': '../'
        }
    return render_template('menu.html', 
                           title=title, 
                           main_desc=main_desc, 
                           footer_desc=footer_desc, 
                           buttons=buttons, 
                           links_in=links)

@app.route('/xingmeng-R.I.P', strict_slashes=False)
def xingmeng_rip():
    title = '醒孟的生平'
    main_desc = '作师，教场戏于火，逐出。又至清泉寺，教场加钠，博众眼，虽钠爆，亦留青烟在，三百余人足以飞升，卒！'
    footer_desc = '本页面只是一个玩笑'
    buttons = [{'text': "返回主页", "cls": "back"}]
    links = {'back': '../'}
    return render_template('menu.html', 
                           title=title, 
                           main_desc=main_desc, 
                           footer_desc=footer_desc, 
                           buttons=buttons, 
                           links_in=links)

@app.route('/sitemap.xml')
@app.route('/robots.txt')
@app.route('/faec5a3f81c341e8b3a79bd7adc03d87.txt')
def static_from_root():
    return send_from_directory(app.static_folder, request.path[1:])

@app.route('/health', methods=['GET', 'HEAD'])
def health():
    return jsonify({
        "status": "ok",
        "uptime_seconds": int(time.time() - START_TIME)
    }), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port, threaded=True)