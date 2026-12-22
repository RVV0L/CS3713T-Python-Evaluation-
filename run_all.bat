@echo off
cd /d "%~dp0"
echo ===== Versions =====
python --version
ver
echo.
echo ===== Generating sample.txt =====
python -c "import random; random.seed(42); words=[''.join(random.choice('abcdefghij') for _ in range(random.randint(2,7))) for _ in range(5000)]; open('sample.txt','w').write(' '.join(random.choice(words) for _ in range(2_000_000)))"
echo.
echo ===== Examples =====
for %%f in (examples\ex1_scope.py examples\ex2_objects.py examples\ex3_errors.py examples\ex4_writability.py examples\ex5_threads.py) do (echo --- %%f & python %%f)
echo.
echo ===== Mini project =====
cd wordfreq
python wordfreq.py ..\sample.txt 5
python -m unittest -v
python wordfreq.py missing.txt
python wordfreq.py ..\sample.txt abc
echo.
pause
