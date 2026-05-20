FROM node:20-alpine AS builder

WORKDIR /app

RUN npm create vite@latest myapp -- --template vue --yes && \
    cd myapp && npm install

COPY App.vue myapp/src/App.vue

RUN cd myapp && npm run build

FROM nginx:stable-alpine

COPY --from=builder /app/myapp/dist /usr/share/nginx/html

EXPOSE 5535