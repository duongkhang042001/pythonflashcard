# Chọn base image
FROM node:18-alpine

# Thư mục làm việc trong container
WORKDIR /app

# Copy các file package.json để cài đặt trước
COPY package*.json ./

# Cài đặt dependencies
RUN npm install

# Copy toàn bộ mã nguồn
COPY . .

# Mở port cho Vite
EXPOSE 5173

# Khởi động ứng dụng Vite
CMD ["npm", "run", "dev"]
