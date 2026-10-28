# Laya : serveur HTTP laya-serve sur CPU, PyTorch en build CPU (sans les couches CUDA). Version figée.
FROM python:3.12-slim
RUN pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu torch \
 && pip install --no-cache-dir "laya[serve]==0.4.16"
ENV TORCH_DISABLE_NATIVE_JIT=1 HF_HOME=/modeles
EXPOSE 8000
CMD ["laya-serve"]
