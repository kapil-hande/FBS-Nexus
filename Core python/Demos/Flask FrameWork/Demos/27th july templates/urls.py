from main import app 
import mycode as c 
app.add_url_rule("/login",view_func=c.login,methods=["GET","POST"])
app.add_url_rule("/welcome",view_func=c.welcome)
