# 李庭空调记账 · 打包 APK 工程

这是一个「网页装进 App」的 Android 工程：页面就在 `app/src/main/assets/index.html`，
启动后离线可用、没有地址栏，导出的 CSV / JSON 备份会直接存到手机「下载」目录。

## 用 GitHub 免费编译（电脑不用装任何开发工具）

1. 打开 <https://github.com>，登录后点右上角 **+ → New repository**。
   - Repository name：`liting-kongtiao`
   - 勾选 **Public**（私有仓库编译会消耗额度，公有免费）
   - 点 **Create repository**
2. 在新仓库页面点 **uploading an existing file**。
3. 把本文件夹里的所有内容（`app`、`.github`、`build.gradle`、`settings.gradle`、`gradle.properties`）
   全选拖进上传框，点 **Commit changes**。
   - 如果浏览器没把 `.github` 上传上去：点 **Add file → Create new file**，
     文件名填 `.github/workflows/build-apk.yml`，把工程里同名文件的内容粘进去，提交即可。
4. 打开仓库顶部 **Actions** 标签，左侧选 **Build APK** → 右侧 **Run workflow** → 绿色按钮。
5. 等 2～4 分钟，刷新页面，点进这次运行记录，页面底部 **Artifacts** 里下载
   `liting-kongtiao-apk.zip`，解压得到 `app-debug.apk`。
6. 传到手机安装（允许「未知来源」）。

## 以后要改页面

改完网页后，只替换 `app/src/main/assets/index.html` 这一个文件，重新上传 → Actions 再跑一次，
得到新 APK。记录在旧 APK 里，记得先导出 JSON 备份，装好新版再导入。

## 用 Android Studio 编译（本机有工具链时）

用 Android Studio 打开本文件夹 → 菜单 Build → Build Bundle(s)/APK(s) → Build APK(s)。

## 说明

- 应用 ID：`com.liting.kongtiao`，版本 1.0.0，最低支持 Android 7.0（API 24）
- 编译首次运行会用 keytool 生成一个固定签名（密码 `liting2027`，别改名），存在 Actions 缓存里，
  所以以后编译出的新 APK 都能直接覆盖安装、记录不丢；如果缓存被 GitHub 清掉（长期不编译会被清），
  新版就会提示「与已安装版本签名不一致」，此时先导出 JSON 备份 → 卸载旧版 → 装新版 → 导入备份
- 要上应用商店需另外做 release 签名，个人用 debug 签名包即可
- 页面通过 `https://appassets.androidplatform.net/assets/index.html` 加载，
  这个域名是 Android 官方的本地资源通道，localStorage 稳定、不怕清缓存丢失
- 导出功能通过原生桥 `ACAndroid.saveFile()` 落盘，浏览器环境自动回退为普通下载
- 语音播报依赖浏览器 TTS，部分机型 WebView 不支持，可能没有声音
