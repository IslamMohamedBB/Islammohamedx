# {HOST} (lives in public_html/{FOLDER} of ctrlsolutions-eg.com)
Options -Indexes
DirectoryIndex index.html
ErrorDocument 404 /404.html

<IfModule mod_rewrite.c>
RewriteEngine On
# the folder is also reachable as ctrlsolutions-eg.com/{FOLDER}/: send it to the subdomain
RewriteCond %{HTTP_HOST} ^(www\.)?ctrlsolutions-eg\.com$ [NC]
RewriteRule ^(.*)$ https://{HOST}/$1 [R=301,L]
# www.{HOST} -> {HOST}
RewriteCond %{HTTP_HOST} ^www\.{HOST_RE}$ [NC]
RewriteRule ^(.*)$ https://{HOST}/$1 [R=301,L]
# Hostinger's placeholder page left in the folder
RewriteRule ^default\.php$ https://{HOST}/ [R=301,L]
# force HTTPS on the subdomain
RewriteCond %{HTTPS} !=on
RewriteRule ^(.*)$ https://{HOST}/$1 [R=301,L]
</IfModule>

<IfModule mod_headers.c>
Header always set X-Content-Type-Options "nosniff"
Header always set Referrer-Policy "strict-origin-when-cross-origin"
Header always set X-Frame-Options "SAMEORIGIN"
<FilesMatch "\.(html|xml|txt)$">
Header set Cache-Control "public, max-age=600"
</FilesMatch>
<FilesMatch "\.(css|js|webp|png|jpg|jpeg|svg|ico|woff2)$">
Header set Cache-Control "public, max-age=31536000, immutable"
</FilesMatch>
</IfModule>

<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript image/svg+xml application/xml text/plain
</IfModule>

AddType image/webp .webp
AddType font/woff2 .woff2
AddDefaultCharset utf-8
