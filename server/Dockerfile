# Python�����C���[�W
FROM python:3.11-slim

# ��ƃf�B���N�g��
WORKDIR /app

# �ˑ��֌W�̃C���X�g�[��
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# �R�[�h�̃R�s�[
COPY . .

# �|�[�g���J
EXPOSE 5000

# �N���R�}���h
#CMD ["python", "app.py"]