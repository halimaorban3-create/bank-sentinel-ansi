

SCENARIOS = [
    {
        "id": "BANK-DEMO-001",
        "name_ar": "محاولة دخول غير معتادة",
        "name_en": "Unusual Login Attempt",
        "description_ar": "محاكاة تسجيل دخول من سياق غير معتاد مع فشل متكرر.",
        "description_en": "Simulated login from an unusual context with repeated failures.",

        "base_score": 58,
        "source_reliability": 70,
        "source_status": "medium",
        "internal_evidence": True,
        "external_indicator": False,
        "independent_sources": 1,

        "evidence_ar": [
            "محاولات دخول فاشلة متعددة",
            "سياق دخول غير مألوف",
            "لا توجد أدلة مستقلة كافية حتى الآن"
        ],
        "evidence_en": [
            "Multiple failed login attempts",
            "Unusual login context",
            "Insufficient independent evidence so far"
        ],

        "reasons_ar": [
            "تكرار محاولات الدخول يرفع مستوى الاشتباه.",
            "غياب دليل مستقل يمنع الجزم بوجود اختراق."
        ],
        "reasons_en": [
            "Repeated login attempts increase suspicion.",
            "Lack of independent evidence prevents confirming a compromise."
        ],

        "recommendation_ar": "مراجعة سجلات المصادقة والتحقق من هوية المستخدم قبل اتخاذ أي إجراء.",
        "recommendation_en": "Review authentication logs and verify the user's identity before taking action."
    },

    {
        "id": "BANK-DEMO-002",
        "name_ar": "مؤشرات تهديد مترابطة",
        "name_en": "Correlated Threat Indicators",
        "description_ar": "محاكاة اجتماع مؤشر خارجي موثوق مع نشاط داخلي غير معتاد.",
        "description_en": "Simulated correlation between an external indicator and unusual internal activity.",

        "base_score": 86,
        "source_reliability": 90,
        "source_status": "high",
        "internal_evidence": True,
        "external_indicator": True,
        "independent_sources": 2,

        "evidence_ar": [
            "مؤشر خارجي ضمن بيانات المحاكاة",
            "نشاط داخلي متزامن",
            "وجود أكثر من مصدر دليل"
        ],
        "evidence_en": [
            "External indicator in demo data",
            "Concurrent internal activity",
            "More than one evidence source"
        ],

        "reasons_ar": [
            "ترابط مصادر الأدلة يزيد مستوى المخاطر.",
            "التزامن بين المؤشرات يستدعي مراجعة عاجلة."
        ],
        "reasons_en": [
            "Correlated evidence sources increase assessed risk.",
            "Timing overlap warrants prompt review."
        ],

        "recommendation_ar": "تصعيد التنبيه إلى فريق الأمن السيبراني ومراجعة الأدلة من مصدر مستقل.",
        "recommendation_en": "Escalate the alert to the cybersecurity team and validate evidence independently."
    },

    {
        "id": "BANK-DEMO-003",
        "name_ar": "مؤشر خارجي ضعيف الثقة",
        "name_en": "Low-Confidence External Indicator",
        "description_ar": "محاكاة مؤشر خارجي غير مكتمل دون دليل داخلي داعم.",
        "description_en": "Simulated incomplete external indicator without supporting internal evidence.",

        "base_score": 18,
        "source_reliability": 20,
        "source_status": "low",
        "internal_evidence": False,
        "external_indicator": True,
        "independent_sources": 1,

        "evidence_ar": [
            "مصدر خارجي منخفض الثقة",
            "لا يوجد نشاط داخلي داعم",
            "المعلومات غير مكتملة"
        ],
        "evidence_en": [
            "Low-confidence external source",
            "No supporting internal activity",
            "Information is incomplete"
        ],

        "reasons_ar": [
            "ضعف موثوقية المصدر يخفض درجة الثقة.",
            "لا توجد أدلة داخلية تؤكد التهديد."
        ],
        "reasons_en": [
            "Low source reliability reduces confidence.",
            "No internal evidence confirms the threat."
        ],

        "recommendation_ar": "عدم التصعيد كحادث مؤكد؛ جمع معلومات إضافية ومراقبة المؤشر.",
        "recommendation_en": "Do not classify as a confirmed incident; gather more information and monitor the indicator."
    }
]
