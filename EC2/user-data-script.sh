


#!/bin/bash
yum -y update
yum install -y httpd
systemctl start httpd
systemctl enable httpd
echo "<h1> this is practice project of ec2 $(hostname) </h1>" > /var/www/html/index.html
