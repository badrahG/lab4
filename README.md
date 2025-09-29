# Лабораторийн ажил №4 – Definition of Done (DoD) ба Unit Testing (TDD)

Энэхүү лабораторийн ажил нь **Definition of Done (DoD)**-ийн ойлголттой танилцаж, 
**Test-Driven Development (TDD)** аргачлалаар энгийн функцийг нэгжийн тесттэй хамт хөгжүүлэх зорилготой.

##  DoD (Definition of Done)
 "done" гэж тооцогдох нөхцөлүүд:
- Код бичигдсэн, стандартын дагуу форматлагдсан (PEP8).
- Бүх unit test амжилттай гүйцэтгэсэн (`pytest`).
- Edge case туршигдсан.
- Code review хийгдсэн.
- Баримт бичиг / тайлбар бичигдсэн.
- GitHub дээр commit хийсэн, CI дээр тест ажилласан.

##  Орчин
- Python 3.8+  
- pytest

Суулгах:
```bash
pip install -r requirements.txt

Жишээ гүйцэтгэл
$ pytest -q
....                                                                [100%]
4 passed in 0.02s
