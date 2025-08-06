from setuptools import setup, find_packages  # ✅ Corrected import

setup(
    name="backend_project",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        'fastapi==0.104.1',
        'uvicorn==0.24.0',
        'pandas==2.1.3',
        'scikit-learn==1.3.2',
        'joblib==1.3.2',
        'python-multipart==0.0.6',
        'pydantic==2.5.0'
    ],
    include_package_data=True,
    zip_safe=False
)
