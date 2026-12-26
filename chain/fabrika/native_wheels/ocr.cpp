/* Copyright (c) 2026 Skillpack contributors. MIT. */
#define PY_SSIZE_T_CLEAN
#include <Python.h>
#include <tesseract/baseapi.h>
#include <tesseract/resultiterator.h>
#include <memory>

static PyObject *recognize(PyObject *self, PyObject *args) {
    const char *datadir, *language;
    const unsigned char *pixels;
    Py_ssize_t count;
    int width, height, psm;
    if (!PyArg_ParseTuple(args, "ssy#iii", &datadir, &language, &pixels, &count, &width, &height, &psm))
        return nullptr;
    if (width < 1 || width > 512 || height < 1 || height > 512 ||
        count != (Py_ssize_t)width * height || (psm != 6 && psm != 7 && psm != 11)) {
        PyErr_SetString(PyExc_ValueError, "invalid image or page segmentation mode");
        return nullptr;
    }
    tesseract::TessBaseAPI api;
    if (api.Init(datadir, language, tesseract::OEM_LSTM_ONLY) != 0) {
        PyErr_SetString(PyExc_ValueError, "OCR model initialization failed");
        return nullptr;
    }
    api.SetPageSegMode(static_cast<tesseract::PageSegMode>(psm));
    api.SetImage(pixels, width, height, 1, width);
    api.SetSourceResolution(300);
    if (api.Recognize(nullptr) != 0) {
        PyErr_SetString(PyExc_ValueError, "OCR recognition failed");
        return nullptr;
    }
    std::unique_ptr<char[]> text(api.GetUTF8Text());
    PyObject *words = PyList_New(0);
    if (!words) return nullptr;
    std::unique_ptr<tesseract::ResultIterator> iterator(api.GetIterator());
    if (iterator) {
        do {
            int left, top, right, bottom;
            std::unique_ptr<char[]> word(iterator->GetUTF8Text(tesseract::RIL_WORD));
            if (word && word[0] && iterator->BoundingBox(tesseract::RIL_WORD, &left, &top, &right, &bottom)) {
                PyObject *entry = Py_BuildValue("{s:s,s:i,s:i,s:i,s:i}", "text", word.get(),
                                                "x", left, "y", top, "width", right-left, "height", bottom-top);
                if (!entry || PyList_Append(words, entry) < 0) {
                    Py_XDECREF(entry);
                    Py_DECREF(words);
                    return nullptr;
                }
                Py_DECREF(entry);
            }
        } while (iterator->Next(tesseract::RIL_WORD));
    }
    PyObject *result = Py_BuildValue("{s:s,s:O}", "text", text ? text.get() : "", "boxes", words);
    Py_DECREF(words);
    return result;
}
static PyMethodDef methods[] = {{"recognize", recognize, METH_VARARGS, "Recognize grayscale pixels with a pinned Tesseract model."}, {NULL, NULL, 0, NULL}};
static struct PyModuleDef module = {PyModuleDef_HEAD_INIT, "_native", NULL, -1, methods};
PyMODINIT_FUNC PyInit__native(void) { return PyModule_Create(&module); }
