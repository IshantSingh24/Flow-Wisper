FROM nginx:1.27-alpine

RUN rm -rf /usr/share/nginx/html/* && \
    sed -i 's/listen       80;/listen       3000;/' /etc/nginx/conf.d/default.conf

COPY dashboard /usr/share/nginx/html

EXPOSE 3000
