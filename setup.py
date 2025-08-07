from setuptools import setup, find_packages

setup(
    name='meu_pacote_python',
    version='0.1.0',
    description='Um pacote de exemplo para processamento de imagens.',
    author='Seu Nome',
    author_email='seu_email@example.com',
    packages=find_packages(),
    install_requires=[
        'Pillow',
    ],
)