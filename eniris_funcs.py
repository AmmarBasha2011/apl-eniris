"""مولّد تلقائياً — مكتبة eniris لـ APL.

مكتبة eniris للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية eniris، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENIRIS_FUNCS = {
    "ينيريس_بوينت_بوينت_بوينت": "eniris.point.point.Point",
    "ينيريس_بوينت_بوينت_بوينت_إلى_جسون": "eniris.point.point.Point.toJson",
    "ينيريس_بوينت_بوينت_بوينت_إلى_سطر_بروتوكول": "eniris.point.point.Point.toLineProtocol",
    "ينيريس_بوينت_بوينت_بوينت_انسخ": "eniris.point.point.Point.copy",
    "ينيريس_بوينت_بوينت_بوينت_فاليدات_ميسوريمينت": "eniris.point.point.Point.validateMeasurement",
    "ينيريس_بوينت_بوينت_بوينت_فاليدات_ناميسباك": "eniris.point.point.Point.validateNamespace",
    "ينيريس_بوينت_بوينت_بوينت_فاليدات_وقت": "eniris.point.point.Point.validateTime",
    "ينيريس_بوينت_بوينت_بوينت_يسكاب_ميسوريمينت": "eniris.point.point.Point.escapeMeasurement",
    "ينيريس_بوينت_بوينت_تاج_ضبط": "eniris.point.point.TagSet",
    "ينيريس_بوينت_بوينت_تاج_ضبط_إلى_سطر_بروتوكول": "eniris.point.point.TagSet.toLineProtocol",
    "ينيريس_بوينت_بوينت_تاج_ضبط_فاليدات_قيمة": "eniris.point.point.TagSet.validateValue",
    "ينيريس_بوينت_بوينت_تاج_ضبط_فاليدات_مفتاح": "eniris.point.point.TagSet.validateKey",
    "ينيريس_بوينت_بوينت_تاج_ضبط_يسكاب_قيمة": "eniris.point.point.TagSet.escapeValue",
    "ينيريس_بوينت_بوينت_تاج_ضبط_يسكاب_مفتاح": "eniris.point.point.TagSet.escapeKey",
    "ينيريس_بوينت_بوينت_فيلد_ضبط": "eniris.point.point.FieldSet",
    "ينيريس_بوينت_بوينت_فيلد_ضبط_إلى_سطر_بروتوكول": "eniris.point.point.FieldSet.toLineProtocol",
    "ينيريس_بوينت_بوينت_فيلد_ضبط_فاليدات_قيمة": "eniris.point.point.FieldSet.validateValue",
    "ينيريس_بوينت_بوينت_فيلد_ضبط_فاليدات_مفتاح": "eniris.point.point.FieldSet.validateKey",
    "ينيريس_بوينت_بوينت_فيلد_ضبط_يسكاب_قيمة": "eniris.point.point.FieldSet.escapeValue",
    "ينيريس_بوينت_بوينت_فيلد_ضبط_يسكاب_مفتاح": "eniris.point.point.FieldSet.escapeKey",
    "ينيريس_بوينت_ناميسباك_V_1_ناميسباك": "eniris.point.namespace.V1Namespace",
    "ينيريس_بوينت_ناميسباك_V_1_ناميسباك_إلى_ورل_باراميتيرس": "eniris.point.namespace.V1Namespace.toUrlParameters",
    "ينيريس_بوينت_ناميسباك_V_1_ناميسباك_انسخ": "eniris.point.namespace.V1Namespace.copy",
    "ينيريس_بوينت_ناميسباك_V_1_ناميسباك_فاليدات_داتاباس": "eniris.point.namespace.V1Namespace.validateDatabase",
    "ينيريس_بوينت_ناميسباك_V_1_ناميسباك_فاليدات_ريتينتيون_بوليسي": "eniris.point.namespace.V1Namespace.validateRetentionPolicy",
    "ينيريس_بوينت_ناميسباك_V_1_ناميسباك_فيرسيون": "eniris.point.namespace.V1Namespace.version",
    "ينيريس_بوينت_ناميسباك_V_2_ناميسباك": "eniris.point.namespace.V2Namespace",
    "ينيريس_بوينت_ناميسباك_V_2_ناميسباك_إلى_ورل_باراميتيرس": "eniris.point.namespace.V2Namespace.toUrlParameters",
    "ينيريس_بوينت_ناميسباك_V_2_ناميسباك_انسخ": "eniris.point.namespace.V2Namespace.copy",
    "ينيريس_بوينت_ناميسباك_V_2_ناميسباك_فاليدات_بوكيت": "eniris.point.namespace.V2Namespace.validateBucket",
    "ينيريس_بوينت_ناميسباك_V_2_ناميسباك_فاليدات_ورجانيزاتيون": "eniris.point.namespace.V2Namespace.validateOrganization",
    "ينيريس_بوينت_ناميسباك_V_2_ناميسباك_فيرسيون": "eniris.point.namespace.V2Namespace.version",
    "ينيريس_بوينت_ناميسباك_V_3_ناميسباك": "eniris.point.namespace.V3Namespace",
    "ينيريس_بوينت_ناميسباك_V_3_ناميسباك_إلى_ورل_باراميتيرس": "eniris.point.namespace.V3Namespace.toUrlParameters",
    "ينيريس_بوينت_ناميسباك_V_3_ناميسباك_انسخ": "eniris.point.namespace.V3Namespace.copy",
    "ينيريس_بوينت_ناميسباك_V_3_ناميسباك_فاليدات_اسم": "eniris.point.namespace.V3Namespace.validateName",
    "ينيريس_بوينت_ناميسباك_V_3_ناميسباك_فيرسيون": "eniris.point.namespace.V3Namespace.version",
    "ينيريس_بوينت_ناميسباك_ناميسباك": "eniris.point.namespace.Namespace",
    "ينيريس_بوينت_ناميسباك_ناميسباك_إلى_جسون": "eniris.point.namespace.Namespace.toJson",
    "ينيريس_بوينت_ناميسباك_ناميسباك_إلى_ورل_باراميتيرس": "eniris.point.namespace.Namespace.toUrlParameters",
    "ينيريس_بوينت_ناميسباك_ناميسباك_إنشاء": "eniris.point.namespace.Namespace.create",
    "ينيريس_بوينت_ناميسباك_ناميسباك_انسخ": "eniris.point.namespace.Namespace.copy",
    "ينيريس_بوينت_ناميسباك_ناميسباك_فيرسيون": "eniris.point.namespace.Namespace.version",
    "ينيريس_بوينت_وريتير_إحصاءات_بوينت_إحصاءات_برينتير": "eniris.point.writer.stats.PointStatsPrinter",
    "ينيريس_بوينت_وريتير_إحصاءات_بوينت_إحصاءات_برينتير_إنشاء_تراكينج_بوينتس": "eniris.point.writer.stats.PointStatsPrinter.createTrackingPoints",
    "ينيريس_بوينت_وريتير_إحصاءات_بوينت_إحصاءات_برينتير_اكتب_بوينتس": "eniris.point.writer.stats.PointStatsPrinter.writePoints",
    "ينيريس_بوينت_وريتير_إحصاءات_بوينت_إحصاءات_برينتير_برينت_إحصاءات": "eniris.point.writer.stats.PointStatsPrinter.printStats",
    "ينيريس_بوينت_وريتير_بوفيريد_إنشاء_بوينت_مفتاح": "eniris.point.writer.buffered.createPointKey",
    "ينيريس_بوينت_وريتير_بوفيريد_بوفيريد_بوينت_إلى_تيليميساج_وريتير": "eniris.point.writer.buffered.BufferedPointToTelemessageWriter",
    "ينيريس_بوينت_وريتير_بوفيريد_بوفيريد_بوينت_إلى_تيليميساج_وريتير_أغلق": "eniris.point.writer.buffered.BufferedPointToTelemessageWriter.close",
    "ينيريس_بوينت_وريتير_بوفيريد_بوفيريد_بوينت_إلى_تيليميساج_وريتير_اكتب_بوينتس": "eniris.point.writer.buffered.BufferedPointToTelemessageWriter.writePoints",
    "ينيريس_بوينت_وريتير_بوفيريد_بوفيريد_بوينت_إلى_تيليميساج_وريتير_دايمون": "eniris.point.writer.buffered.BufferedPointToTelemessageWriterDaemon",
    "ينيريس_بوينت_وريتير_بوفيريد_بوفيريد_بوينت_إلى_تيليميساج_وريتير_دايمون_شغّل": "eniris.point.writer.buffered.BufferedPointToTelemessageWriterDaemon.run",
    "ينيريس_بوينت_وريتير_بوفيريد_بوينت_بوفير": "eniris.point.writer.buffered.PointBuffer",
    "ينيريس_بوينت_وريتير_بوفيريد_بوينت_بوفير_ألحق": "eniris.point.writer.buffered.PointBuffer.append",
    "ينيريس_بوينت_وريتير_بوفيريد_بوينت_بوفير_إلى_بوينتس": "eniris.point.writer.buffered.PointBuffer.toPoints",
    "ينيريس_بوينت_وريتير_بوفيريد_بوينت_بوفير_إلى_تيليميساج": "eniris.point.writer.buffered.PointBuffer.toTelemessage",
    "ينيريس_بوينت_وريتير_بوفيريد_بوينت_بوفير_قاموس": "eniris.point.writer.buffered.PointBufferDict",
    "ينيريس_بوينت_وريتير_بوفيريد_بوينت_بوفير_قاموس_إيقاف": "eniris.point.writer.buffered.PointBufferDict.stop",
    "ينيريس_بوينت_وريتير_بوفيريد_بوينت_بوفير_قاموس_اكتب_بوينتس": "eniris.point.writer.buffered.PointBufferDict.writePoints",
    "ينيريس_بوينت_وريتير_بوفيريد_بوينت_بوفير_قاموس_فلوش": "eniris.point.writer.buffered.PointBufferDict.flush",
    "ينيريس_بوينت_وريتير_بوفيريد_بوينت_بوفير_كالكولات_نر_يكسترا_بايتات": "eniris.point.writer.buffered.PointBuffer.calculateNrExtraBytes",
    "ينيريس_بوينت_وريتير_بوفيريد_نيف_بوفيريد_بوينت_إلى_تيليميساج_وريتير": "eniris.point.writer.buffered.NaiveBufferedPointToTelemessageWriter",
    "ينيريس_بوينت_وريتير_بوفيريد_نيف_بوفيريد_بوينت_إلى_تيليميساج_وريتير_أغلق": "eniris.point.writer.buffered.NaiveBufferedPointToTelemessageWriter.close",
    "ينيريس_بوينت_وريتير_بوفيريد_نيف_بوفيريد_بوينت_إلى_تيليميساج_وريتير_اكتب_بوينتس": "eniris.point.writer.buffered.NaiveBufferedPointToTelemessageWriter.writePoints",
    "ينيريس_بوينت_وريتير_ديريكت_ديريكت_بوينت_إلى_تيليميساج_وريتير": "eniris.point.writer.direct.DirectPointToTelemessageWriter",
    "ينيريس_بوينت_وريتير_ديريكت_ديريكت_بوينت_إلى_تيليميساج_وريتير_اكتب_بوينتس": "eniris.point.writer.direct.DirectPointToTelemessageWriter.writePoints",
    "ينيريس_بوينت_وريتير_صفّي_بوينت_دوبليكات_صفّي": "eniris.point.writer.filter.PointDuplicateFilter",
    "ينيريس_بوينت_وريتير_صفّي_بوينت_دوبليكات_صفّي_احذف_منتهي_ينتريس": "eniris.point.writer.filter.PointDuplicateFilter.deleteExpiredEntries",
    "ينيريس_بوينت_وريتير_صفّي_بوينت_دوبليكات_صفّي_اكتب_بوينتس": "eniris.point.writer.filter.PointDuplicateFilter.writePoints",
    "ينيريس_بوينت_وريتير_وريتير_بوينت_إلى_تيليميساج_وريتير": "eniris.point.writer.writer.PointToTelemessageWriter",
    "ينيريس_بوينت_وريتير_وريتير_بوينت_إلى_تيليميساج_وريتير_أغلق": "eniris.point.writer.writer.PointToTelemessageWriter.close",
    "ينيريس_بوينت_وريتير_وريتير_بوينت_إلى_تيليميساج_وريتير_اكتب_بوينتس": "eniris.point.writer.writer.PointToTelemessageWriter.writePoints",
    "ينيريس_بوينت_وريتير_وريتير_بوينت_إلى_تيليميساج_وريتير_فلوش": "eniris.point.writer.writer.PointToTelemessageWriter.flush",
    "ينيريس_بوينت_وريتير_وريتير_بوينت_برينتير": "eniris.point.writer.writer.PointPrinter",
    "ينيريس_بوينت_وريتير_وريتير_بوينت_برينتير_اكتب_بوينتس": "eniris.point.writer.writer.PointPrinter.writePoints",
    "ينيريس_بوينت_وريتير_وريتير_بوينت_وريتير": "eniris.point.writer.writer.PointWriter",
    "ينيريس_بوينت_وريتير_وريتير_بوينت_وريتير_أغلق": "eniris.point.writer.writer.PointWriter.close",
    "ينيريس_بوينت_وريتير_وريتير_بوينت_وريتير_اكتب_بوينتس": "eniris.point.writer.writer.PointWriter.writePoints",
    "ينيريس_بوينت_وريتير_وريتير_بوينت_وريتير_فلوش": "eniris.point.writer.writer.PointWriter.flush",
    "ينيريس_بوينت_وريتير_وريتير_بوينت_وريتير_مزخرف": "eniris.point.writer.writer.PointWriterDecorator",
    "ينيريس_بوينت_وريتير_وريتير_بوينت_وريتير_مزخرف_أغلق": "eniris.point.writer.writer.PointWriterDecorator.close",
    "ينيريس_بوينت_وريتير_وريتير_بوينت_وريتير_مزخرف_اكتب_بوينتس": "eniris.point.writer.writer.PointWriterDecorator.writePoints",
    "ينيريس_بوينت_وريتير_وريتير_بوينت_وريتير_مزخرف_فلوش": "eniris.point.writer.writer.PointWriterDecorator.flush",
    "ينيريس_تيليميساج_تيليميساج_تيليميساج": "eniris.telemessage.telemessage.Telemessage",
    "ينيريس_تيليميساج_تيليميساج_تيليميساج_إلى_جسون": "eniris.telemessage.telemessage.Telemessage.toJson",
    "ينيريس_تيليميساج_تيليميساج_تيليميساج_نر_بايتات": "eniris.telemessage.telemessage.Telemessage.nrBytes",
    "ينيريس_تيليميساج_وريتير_باكجراوند_باكجراوند_تيليميساج_وريتير": "eniris.telemessage.writer.background.BackgroundTelemessageWriter",
    "ينيريس_تيليميساج_وريتير_باكجراوند_باكجراوند_تيليميساج_وريتير_أغلق": "eniris.telemessage.writer.background.BackgroundTelemessageWriter.close",
    "ينيريس_تيليميساج_وريتير_باكجراوند_باكجراوند_تيليميساج_وريتير_اكتب_تيليميساج": "eniris.telemessage.writer.background.BackgroundTelemessageWriter.writeTelemessage",
    "ينيريس_تيليميساج_وريتير_باكجراوند_باكجراوند_تيليميساج_وريتير_دايمون": "eniris.telemessage.writer.background.BackgroundTelemessageWriterDaemon",
    "ينيريس_تيليميساج_وريتير_باكجراوند_باكجراوند_تيليميساج_وريتير_دايمون_أغلق": "eniris.telemessage.writer.background.BackgroundTelemessageWriterDaemon.close",
    "ينيريس_تيليميساج_وريتير_باكجراوند_باكجراوند_تيليميساج_وريتير_دايمون_إيقاف": "eniris.telemessage.writer.background.BackgroundTelemessageWriterDaemon.stop",
    "ينيريس_تيليميساج_وريتير_باكجراوند_باكجراوند_تيليميساج_وريتير_دايمون_اكتب_تيليميساج": "eniris.telemessage.writer.background.BackgroundTelemessageWriterDaemon.writeTelemessage",
    "ينيريس_تيليميساج_وريتير_باكجراوند_باكجراوند_تيليميساج_وريتير_دايمون_شغّل": "eniris.telemessage.writer.background.BackgroundTelemessageWriterDaemon.run",
    "ينيريس_تيليميساج_وريتير_باكجراوند_باكجراوند_تيليميساج_وريتير_دايمون_فلوش": "eniris.telemessage.writer.background.BackgroundTelemessageWriterDaemon.flush",
    "ينيريس_تيليميساج_وريتير_باكجراوند_تيليميساج_غلاف": "eniris.telemessage.writer.background.TelemessageWrapper",
    "ينيريس_تيليميساج_وريتير_باكجراوند_تيليميساج_غلاف_ينكريمينت_سوب_يد": "eniris.telemessage.writer.background.TelemessageWrapper.incrementSubId",
    "ينيريس_تيليميساج_وريتير_بوليد_بوليد_تيليميساج_سنابشوت_دايمون": "eniris.telemessage.writer.pooled.PooledTelemessageSnapshotDaemon",
    "ينيريس_تيليميساج_وريتير_بوليد_بوليد_تيليميساج_سنابشوت_دايمون_شغّل": "eniris.telemessage.writer.pooled.PooledTelemessageSnapshotDaemon.run",
    "ينيريس_تيليميساج_وريتير_بوليد_بوليد_تيليميساج_سنابشوت_دايمون_فيكس_سنافوتس": "eniris.telemessage.writer.pooled.PooledTelemessageSnapshotDaemon.fixSnaphots",
    "ينيريس_تيليميساج_وريتير_بوليد_بوليد_تيليميساج_وريتير": "eniris.telemessage.writer.pooled.PooledTelemessageWriter",
    "ينيريس_تيليميساج_وريتير_بوليد_بوليد_تيليميساج_وريتير_أغلق": "eniris.telemessage.writer.pooled.PooledTelemessageWriter.close",
    "ينيريس_تيليميساج_وريتير_بوليد_بوليد_تيليميساج_وريتير_اكتب_تيليميساج": "eniris.telemessage.writer.pooled.PooledTelemessageWriter.writeTelemessage",
    "ينيريس_تيليميساج_وريتير_بوليد_بوليد_تيليميساج_وريتير_دايمون": "eniris.telemessage.writer.pooled.PooledTelemessageWriterDaemon",
    "ينيريس_تيليميساج_وريتير_بوليد_بوليد_تيليميساج_وريتير_دايمون_شغّل": "eniris.telemessage.writer.pooled.PooledTelemessageWriterDaemon.run",
    "ينيريس_تيليميساج_وريتير_بوليد_بوليد_تيليميساج_وريتير_فلوش": "eniris.telemessage.writer.pooled.PooledTelemessageWriter.flush",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف": "eniris.telemessage.writer.pooled.TelemessageWrapper",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_احذف_سنابشوت": "eniris.telemessage.writer.pooled.TelemessageWrapper.removeSnapshot",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_انتظار": "eniris.telemessage.writer.pooled.TelemessageWrapper.wait",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_حدّث_سنابشوت": "eniris.telemessage.writer.pooled.TelemessageWrapper.updateSnapshot",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_حمّل_سنابشوت": "eniris.telemessage.writer.pooled.TelemessageWrapper.loadSnapshot",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_حمّل_سنابشوتس_فروم_ديريكتوري": "eniris.telemessage.writer.pooled.TelemessageWrapper.loadSnapshotsFromDirectory",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_ريستشيدول": "eniris.telemessage.writer.pooled.TelemessageWrapper.reschedule",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_ساف_سنابشوت": "eniris.telemessage.writer.pooled.TelemessageWrapper.saveSnapshot",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_فينيش": "eniris.telemessage.writer.pooled.TelemessageWrapper.finish",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_كويوي": "eniris.telemessage.writer.pooled.TelemessageWrapperQueue",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_كويوي_أضف_ويتينج": "eniris.telemessage.writer.pooled.TelemessageWrapperQueue.addWaiting",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_كويوي_إيقاف": "eniris.telemessage.writer.pooled.TelemessageWrapperQueue.stop",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_كويوي_احذف_اكتيف": "eniris.telemessage.writer.pooled.TelemessageWrapperQueue.removeActive",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_كويوي_جلب_كونتينت_عند_جديد_ميساج": "eniris.telemessage.writer.pooled.TelemessageWrapperQueue.getContentOnNewMessage",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_كويوي_عند_ويتينج_إلى_اكتيف": "eniris.telemessage.writer.pooled.TelemessageWrapperQueue.onWaitingToActive",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_كويوي_كونتينت": "eniris.telemessage.writer.pooled.TelemessageWrapperQueue.content",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_هل_فينيشيد": "eniris.telemessage.writer.pooled.TelemessageWrapper.isFinished",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_يملك_سنابشوت": "eniris.telemessage.writer.pooled.TelemessageWrapper.hasSnapshot",
    "ينيريس_تيليميساج_وريتير_بوليد_تيليميساج_غلاف_ينكريمينت_سوب_يد": "eniris.telemessage.writer.pooled.TelemessageWrapper.incrementSubId",
    "ينيريس_تيليميساج_وريتير_جزيبيد_G_اضمم_تيليميساج_وريتير": "eniris.telemessage.writer.gzipped.GZipTelemessageWriter",
    "ينيريس_تيليميساج_وريتير_جزيبيد_G_اضمم_تيليميساج_وريتير_أغلق": "eniris.telemessage.writer.gzipped.GZipTelemessageWriter.close",
    "ينيريس_تيليميساج_وريتير_جزيبيد_G_اضمم_تيليميساج_وريتير_اكتب_تيليميساج": "eniris.telemessage.writer.gzipped.GZipTelemessageWriter.writeTelemessage",
    "ينيريس_تيليميساج_وريتير_جزيبيد_G_اضمم_تيليميساج_وريتير_فلوش": "eniris.telemessage.writer.gzipped.GZipTelemessageWriter.flush",
    "ينيريس_تيليميساج_وريتير_ديريكت_ديريكت_تيليميساج_وريتير": "eniris.telemessage.writer.direct.DirectTelemessageWriter",
    "ينيريس_تيليميساج_وريتير_ديريكت_ديريكت_تيليميساج_وريتير_أغلق": "eniris.telemessage.writer.direct.DirectTelemessageWriter.close",
    "ينيريس_تيليميساج_وريتير_ديريكت_ديريكت_تيليميساج_وريتير_اكتب_تيليميساج": "eniris.telemessage.writer.direct.DirectTelemessageWriter.writeTelemessage",
    "ينيريس_تيليميساج_وريتير_ديريكت_ديريكت_تيليميساج_وريتير_ونيكسبيكتيد_ريسبونس": "eniris.telemessage.writer.direct.DirectTelemessageWriterUnexpectedResponse",
    "ينيريس_تيليميساج_وريتير_وريتير_تيليميساج_برينتير": "eniris.telemessage.writer.writer.TelemessagePrinter",
    "ينيريس_تيليميساج_وريتير_وريتير_تيليميساج_برينتير_أغلق": "eniris.telemessage.writer.writer.TelemessagePrinter.close",
    "ينيريس_تيليميساج_وريتير_وريتير_تيليميساج_برينتير_اكتب_تيليميساج": "eniris.telemessage.writer.writer.TelemessagePrinter.writeTelemessage",
    "ينيريس_تيليميساج_وريتير_وريتير_تيليميساج_وريتير": "eniris.telemessage.writer.writer.TelemessageWriter",
    "ينيريس_تيليميساج_وريتير_وريتير_تيليميساج_وريتير_أغلق": "eniris.telemessage.writer.writer.TelemessageWriter.close",
    "ينيريس_تيليميساج_وريتير_وريتير_تيليميساج_وريتير_اكتب_تيليميساج": "eniris.telemessage.writer.writer.TelemessageWriter.writeTelemessage",
    "ينيريس_تيليميساج_وريتير_وريتير_تيليميساج_وريتير_فلوش": "eniris.telemessage.writer.writer.TelemessageWriter.flush",
    "ينيريس_دريفير_إعادة_محاولة_ريكويست": "eniris.driver.retryRequest",
    "ينيريس_دريفير_ابي_دريفير": "eniris.driver.ApiDriver",
    "ينيريس_دريفير_ابي_دريفير_أغلق": "eniris.driver.ApiDriver.close",
    "ينيريس_دريفير_ابي_دريفير_احذف": "eniris.driver.ApiDriver.delete",
    "ينيريس_دريفير_ابي_دريفير_اكسيستوكين": "eniris.driver.ApiDriver.accesstoken",
    "ينيريس_دريفير_ابي_دريفير_بوت": "eniris.driver.ApiDriver.put",
    "ينيريس_دريفير_ابي_دريفير_بوست": "eniris.driver.ApiDriver.post",
    "ينيريس_دريفير_ابي_دريفير_جلب": "eniris.driver.ApiDriver.get",
    "ينيريس_دريفير_ابي_دريفير_ريفريشتوكين": "eniris.driver.ApiDriver.refreshtoken",
    "ينيريس_دريفير_اوثينتيكاتيون_فيلور": "eniris.driver.AuthenticationFailure",
    "ينيريس_دريفير_برينت_كوارجس": "eniris.driver.printKwargs",
}

ENIRIS_CONSTS = {
    "ينيريس_بوينت_وريتير_بوفيريد_نانوسيكوند_كونفيرسيون": "eniris.point.writer.buffered.NANOSECOND_CONVERSION",
    "ينيريس_بوينت_وريتير_صفّي_نانوسيكوند_كونفيرسيون": "eniris.point.writer.filter.NANOSECOND_CONVERSION",
    "ينيريس_دريفير_ريفريشتوكين_فريشنيس_دوراتيون_S": "eniris.driver.REFRESHTOKEN_FRESHNESS_DURATION_S",
    "ينيريس_دريفير_ريفريشتوكين_ليفيتيم_دوراتيون_S": "eniris.driver.REFRESHTOKEN_LIFETIME_DURATION_S",
}

IMPORT_MODULES = ['eniris', 'eniris.driver', 'eniris.point.namespace', 'eniris.point.point', 'eniris.point.writer.buffered', 'eniris.point.writer.direct', 'eniris.point.writer.filter', 'eniris.point.writer.stats', 'eniris.point.writer.writer', 'eniris.telemessage.telemessage', 'eniris.telemessage.writer.background', 'eniris.telemessage.writer.direct', 'eniris.telemessage.writer.gzipped', 'eniris.telemessage.writer.pooled', 'eniris.telemessage.writer.writer']
IMPORT_CHECK = r"(?<![\w.])(?:eniris)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENIRIS_HELP = [
    "# eniris - مكتبة eniris للغة APL",
]

_ENIRIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _eniris_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENIRIS_CONSTS:
        return ENIRIS_CONSTS[word]
    if word in ENIRIS_FUNCS:
        return ENIRIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENIRIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENIRIS_TOKEN.sub(_eniris_replace, text)
