from flask import Flask, redirect, render_template
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/kill-jiyu', strict_slashes=False)
def kill_jiyu():
    title = "KILL极域"
    main_desc = "极域破解相关工具下载，让你在信息课上自由"
    footer_desc = "本页面和上述软件没有任何关系，使用后果自负"
    buttons = [
        {"text": "下载JiYuTrainer", "cls": "tra"},
        {"text": "下载极域反控制", "cls": "txs"},
        {"text": "下载Astrum For Online Classroom","cls": "jys"},
        {"text": "返回主页", "cls": "back"},
        ]
    links = {
			'tra': 'https://github.com/imengyu/JiYuTrainer/releases/download/latest/JiYuTrainer.exe',
			'txs': 'https://wwiy.lanzouj.com/iZwTm1c819zc',
			'jys': r'https://gitee.com/gscceo/download/releases/download/v4.5.2/Astrum%20For%20Online%20Classroom%204.5.2.exe',
			'back': '../'
	    }
    return render_template('second_menu.html', 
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
    return render_template('second_menu.html', 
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
    return render_template('second_menu.html', 
                           title=title, 
                           main_desc=main_desc, 
                           footer_desc=footer_desc, 
                           buttons=buttons, 
                           links_in=links)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)