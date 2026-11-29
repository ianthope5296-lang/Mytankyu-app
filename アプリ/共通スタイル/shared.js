/* 3つのアプリで 共通の しくみ。値や ルールは デザインシステム「My たんきゅう」と 同じ。 */

// 「見やすい いろ」(高コントラスト)の 切りかえ。
// 画面の 左下に ボタンを 1つ 出す。えらんだ ほうは この 端末に おぼえておく。
(function(){
  var KEY = 'tankyu-contrast';
  var on = false;
  try{ on = localStorage.getItem(KEY) === '1'; }catch(e){}
  function apply(){
    document.documentElement.setAttribute('data-theme', on ? 'contrast' : 'light');
    var b = document.getElementById('contrast-toggle');
    if(b){
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.textContent = on ? '🔆 ふつうの いろに もどす' : '🔆 見やすい いろ';
    }
  }
  window.toggleContrast = function(){
    on = !on;
    try{ localStorage.setItem(KEY, on ? '1' : '0'); }catch(e){}
    apply();
  };
  function addButton(){
    if(document.getElementById('contrast-toggle')) return;
    // <body data-contrast-in-menu> の アプリは、じぶんの メニューに 切りかえを 入れるので ボタンを 出さない
    if(document.body.hasAttribute('data-contrast-in-menu')) return;
    var b = document.createElement('button');
    b.type = 'button';
    b.id = 'contrast-toggle';
    b.className = 'contrast-toggle';
    b.onclick = window.toggleContrast;
    document.body.appendChild(b);
    apply();
  }
  apply();
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', addButton);
  else addButton();
})();
