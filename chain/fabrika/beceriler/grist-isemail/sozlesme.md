# grist-isemail

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi ISEMAIL. Tek iş.

Komut, kaynakta yazdığı gibi: `ISEMAIL(value)`.

Kaynaktaki açıklama:

```
Returns whether a value is a valid email address.

Note that checking email validity is not an exact science. The technical standard considers many
email addresses valid that are not used in practice, and would not be considered valid by most
users. Instead, we follow Google Sheets implementation, with some differences, noted below.

>>> ISEMAIL("Abc.123@example.com")
True
>>> ISEMAIL("Bob_O-Reilly+tag@example.com")
True
>>> ISEMAIL("John Doe")
False
>>> ISEMAIL("john@aol...com")
False

More tests:                                             Google Sheets   Grist
                                                        -------------   -----
>>> ISEMAIL("Abc@example.com")                              # True,     True
True
>>> ISEMAIL("Abc.123@example.com")                          # True,     True
True
>>> ISEMAIL("foo@bar.com")                                  # True,     True
True
>>> ISEMAIL("asdf@com.zt")                                  # True,     True
True
>>> ISEMAIL("Bob_O-Reilly+tag@example.com")                 # True,     True
True
>>> ISEMAIL("john@server.department.company.com")           # True,     True
True
>>> ISEMAIL("asdf@mail.ru")                                 # True,     True
True
>>> ISEMAIL("fabio@foo.qwer.COM")                           # True,     True
True
>>> ISEMAIL("user+mailbox/department=shipping@example.com") # False,    True
True
>>> ISEMAIL(u"user+mailbox/department=shipping@example.com") # False,    True
True
>>> ISEMAIL("customer/department=shipping@example.com")     # False,    True
True
>>> ISEMAIL("Bob_O'Reilly+tag@example.com")                 # False,    True
True
>>> ISEMAIL("marie@isola.corsica")                          # False,    True
True
>>> ISEMAIL("fabio@disapproved.solutions")                  # False,    True
True
>>> ISEMAIL(u"фыва@mail.ru")                                # False,    True
True
>>> ISEMAIL("my@baddash.-.com")                             # True,     False
False
>>> ISEMAIL("my@baddash.-a.com")                            # True,     False
False
>>> ISEMAIL("my@baddash.b-.com")                            # True,     False
False
>>> ISEMAIL("john@-.com")                                   # True,     False
False
>>> ISEMAIL("!def!xyz%abc@example.com")                     # False,    False
False
>>> ISEMAIL("!#$%&'*+-/=?^_`.{|}~@example.com")             # False,    False
False
>>> ISEMAIL(u"伊昭傑@郵件.商務")                             # False,    False
False
>>> ISEMAIL(u"राम@मोहन.ईन्फो")                                    # False,    Fale
False
>>> ISEMAIL(u"юзер@екзампл.ком")                             # False,    False
False
>>> ISEMAIL(u"θσερ@εχαμπλε.ψομ")                             # False,    False
False
>>> ISEMAIL(u"葉士豪@臺網中心.tw")                           # False,    False
False
>>> ISEMAIL(u"jeff@臺網中心.tw")                             # False,    False
False
>>> ISEMAIL(u"葉士豪@臺網中心.台灣")                         # False,    False
False
>>> ISEMAIL(u"jeff葉@臺網中心.tw")                           # False,    False
False
>>> ISEMAIL("my．name@domain.com")                          # False,    False
False
>>> ISEMAIL("my.name@domain．com")                          # False,    False
False
>>> ISEMAIL("my@.leadingdot.com")                           # False,    False
False
>>> ISEMAIL("my@．．leadingfwdot.com")                      # False,    False
False
>>> ISEMAIL("my@..twodots.com")                             # False,    False
False
>>> ISEMAIL("my@twodots..com")                              # False,    False
False
>>> ISEMAIL(".leadingdot@domain.com")                       # False,    False
False
>>> ISEMAIL("..twodots@domain.com")                         # False,    False
False
>>> ISEMAIL("twodots..here@domain.com")                     # False,    False
False
>>> ISEMAIL("me@⒈wouldbeinvalid.com")                       # False,    False
False
>>> ISEMAIL("Foo Bar <a+2asdf@qwer.bar.com>")               # False,    False
False
>>> ISEMAIL("Abc\@def@example.com")                        # False,    False
False
>>> ISEMAIL("foo@bar@google.com")                           # False,    False
False
>>> ISEMAIL("john@aol...com")                               # False,    False
False
>>> ISEMAIL("x@ทีเอชนิค.ไทย")                                 # False,    False
False
>>> ISEMAIL("asdf@mail")                                    # False,    False
False
>>> ISEMAIL("example@良好Mail.中国")                        # False,    False
False
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/info.py satır 275.
