package uz.davronov.law;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.*;
import java.io.*;
public final class Main extends Activity {
 private WebView view;
 private static final String URL="https://appassets.androidplatform.net/index.html";
 @Override protected void onCreate(Bundle state) {
  super.onCreate(state);
  view=new WebView(this);
  view.setOnApplyWindowInsetsListener((v,insets)->{v.setPadding(insets.getSystemWindowInsetLeft(),insets.getSystemWindowInsetTop(),insets.getSystemWindowInsetRight(),insets.getSystemWindowInsetBottom());return insets;});
  setContentView(view);
  WebSettings s=view.getSettings();
  s.setJavaScriptEnabled(true);
  s.setDomStorageEnabled(true);
  s.setAllowFileAccess(false);
  s.setAllowContentAccess(false);
  s.setBlockNetworkLoads(true);
  s.setGeolocationEnabled(false);
  s.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
  view.setWebViewClient(new WebViewClient(){
   public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest r){return !r.getUrl().toString().split("#",2)[0].equals(URL);}
   public WebResourceResponse shouldInterceptRequest(WebView v,WebResourceRequest r){
    if(URL.equals(r.getUrl().toString()))try{return new WebResourceResponse("text/html","UTF-8",getAssets().open("index.html"));}catch(IOException ignored){}
    return new WebResourceResponse("text/plain","UTF-8",null);
   }
  });
  view.setWebChromeClient(new WebChromeClient());
  view.loadUrl(URL);
 }
 @Override public void onBackPressed(){if(view.canGoBack())view.goBack();else super.onBackPressed();}
}
