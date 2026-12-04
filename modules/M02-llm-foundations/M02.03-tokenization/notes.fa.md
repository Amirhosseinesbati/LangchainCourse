# M02.03 — Tokenization و BPE

هدف: ادغام زوج‌ها در BPE را اجرا کنید و محدودیت شمارش توکن فارسی و انگلیسی را توضیح دهید.

## چرا Token؟
مدل روی شناسه‌های گسسته و بردارهای متناظر کار می‌کند. یک توکن الزاماً واژه نیست؛ می‌تواند زیرواژه، نویسه یا قطعه بایت باشد. tokenizer تابع تبدیل متن به شناسه و decode معکوس تقریبی یا دقیق بسته به preprocessing است. تعداد کاراکتر یا واژه تخمین قطعی هزینه نیست؛ tokenizer واقعی مدل تعیین‌کننده است.

## الگوریتم BPE
نسخه آموزشی از نویسه‌ها آغاز می‌کند، بسامد زوج مجاور را در corpus می‌شمارد، پرتکرارترین زوج را ادغام و این عمل را تکرار می‌کند. در تساوی، ترتیب واژه‌نامه‌ای برای تکرارپذیری انتخاب می‌کنیم. encoding ادغام‌های آموخته‌شده را به ترتیب اعمال می‌کند. مثال انگلیسی low, low, lower یا فارسی سلام، سلام، سلامت. مدل واقعی ممکن است byte-level BPE، pretokenizer، normalizer، special tokens و vocabulary متفاوت داشته باشد؛ این کد tokenizer واقعی GPT نیست.

## فارسی
نیم‌فاصله، نویسه‌های ی/ي و ک/ك، اعراب و فاصله‌ها روی توکن‌بندی اثر دارند. normalizer ممکن است بعضی تفاوت‌ها را حذف کند؛ در کاربرد حقوقی یا نقل قول حفظ متن اصلی مهم است. برای مقایسه دو زبان باید متن‌های هم‌معنی، tokenizer ثابت و نسخه دقیق ثبت شوند. از نسبت ثابت برای همه زبان‌ها استفاده نکنید.

## ارتباط با مهندسی
بودجه context شامل ورودی و خروجی و قالب پیام است؛ شمارش محلی ممکن است overhead سرویس را در بر نگیرد. در AvalAI برای هر مدل باید usage گزارش‌شده و قابلیت tokenizer را بررسی کنیم. ادغام آموزشی صرفاً توضیح الگوریتم است و مبنای تخمین صورت‌حساب نیست.

## تمرین عملی
BPE دستی و آموزش واقعی tokenizer با کتابخانه Tokenizers.

## جمع‌بندی
ادغام زوج‌ها در BPE را اجرا کنید و محدودیت شمارش توکن فارسی و انگلیسی را توضیح دهید.

منابع و وضعیت بررسی در references.md. این نسخه پیش‌نویس است، نه مجوز ضبط.

## بازبینی تکمیلی: آموزش tokenizer واقعی

در پیکره low، low، lower زوج‌های l,o و o,w هرکدام سه بار رخ می‌دهند. با قانون رفع تساوی مشخص می‌توان ابتدا l,o را ادغام کرد؛ سپس lo,w ادغام می‌شوند. در آزمایش واقعی کتابخانه tokenizers، واژگان BPE بر داده کوچک فارسی و انگلیسی آموزش می‌بینند. خروجی توکن‌ها و شناسه‌ها را مشاهده کنید و نیم‌فاصله را تغییر دهید. این tokenizer آموزشی با tokenizer مدل تجاری یکسان نیست؛ شمارش هزینه API باید با tokenizer یا usage مدل واقعی انجام شود.


## کارگاه BPE
برای corpus low، low، lower دو زوج l,o و o,w هرکدام سه بار رخ می‌دهند. با رفع تساوی واژه‌نامه‌ای l,o انتخاب می‌شود. سپس lo,w سه بار ظاهر می‌شود.

| مرحله | low | lower |
|---|---|---|
| آغاز | l o w | l o w e r |
| merge 1 | lo w | lo w e r |
| merge 2 | low | low e r |

در مرحله بعد e,r و low,e یک بار رخ می‌دهند؛ e,r انتخاب می‌شود. در encoding قواعد آموخته‌شده به ترتیب اعمال می‌شوند. pipeline واقعی متن → normalizer در صورت تنظیم → pretokenizer → BPE → IDs است؛ decoder بازسازی را تعیین می‌کند.

```python
from tokenizers import Tokenizer
from tokenizers.models import BPE
from tokenizers.pre_tokenizers import Whitespace
from tokenizers.trainers import BpeTrainer
tok = Tokenizer(BPE(unk_token="[UNK]"))
tok.pre_tokenizer = Whitespace()
tok.train_from_iterator(
    ["سلام دنیا", "سلامت", "hello world", "hello", "می‌روم میروم", "کتاب"],
    BpeTrainer(vocab_size=50, special_tokens=["[UNK]"])
)
for sentence in ["می‌روم", "میروم"]:
    encoded = tok.encode(sentence)
    print(encoded.tokens, encoded.ids)
```

این tokenizer واقعیِ آموزشی است، نه tokenizer مدل تجاری. نیم‌فاصله U+200C، ی فارسی U+06CC و ی عربی U+064A متفاوت‌اند. بازسازی دقیق فاصله‌ها به preprocessing و decoder وابسته است. corpus آزمون را به train tokenizer اضافه نکنید. Token ID با embedding یکسان نیست؛ دومی بردار عددی است.
