/* Copyright (c) 2026 Skillpack contributors. MIT. */
#define PY_SSIZE_T_CLEAN
#include <Python.h>
#include <openssl/crypto.h>
#include <openssl/evp.h>
#include <openssl/rsa.h>
#include <openssl/x509.h>

static PyObject *sign_sha256(PyObject *self, PyObject *args) {
    const unsigned char *key_der, *cert_der, *message;
    Py_ssize_t key_len, cert_len, message_len;
    PKCS8_PRIV_KEY_INFO *key_info = NULL;
    EVP_PKEY *key = NULL;
    X509 *certificate = NULL;
    EVP_MD_CTX *context = NULL;
    EVP_PKEY_CTX *key_context = NULL;
    PyObject *result = NULL;
    unsigned char *signature = NULL;
    size_t signature_len = 0;
    if (!PyArg_ParseTuple(args, "y#y#y#", &key_der, &key_len, &cert_der, &cert_len,
                          &message, &message_len)) return NULL;
    if (key_len < 1 || key_len > 4096 || cert_len < 1 || cert_len > 4096 ||
        message_len < 1 || message_len > 65536) goto invalid;
    if (OPENSSL_init_crypto(OPENSSL_INIT_NO_LOAD_CONFIG, NULL) != 1) goto invalid;
    const unsigned char *key_cursor = key_der;
    const unsigned char *cert_cursor = cert_der;
    key_info = d2i_PKCS8_PRIV_KEY_INFO(NULL, &key_cursor, (long)key_len);
    certificate = d2i_X509(NULL, &cert_cursor, (long)cert_len);
    if (key_info == NULL || key_cursor != key_der + key_len || certificate == NULL ||
        cert_cursor != cert_der + cert_len) goto invalid;
    key = EVP_PKCS82PKEY(key_info);
    if (key == NULL || EVP_PKEY_base_id(key) != EVP_PKEY_RSA ||
        EVP_PKEY_get_bits(key) < 2048 || EVP_PKEY_get_bits(key) > 4096 ||
        X509_check_private_key(certificate, key) != 1) goto invalid;
    context = EVP_MD_CTX_new();
    if (context == NULL || EVP_DigestSignInit(context, &key_context, EVP_sha256(), NULL, key) != 1 ||
        EVP_PKEY_CTX_set_rsa_padding(key_context, RSA_PKCS1_PADDING) <= 0 ||
        EVP_DigestSignUpdate(context, message, (size_t)message_len) != 1 ||
        EVP_DigestSignFinal(context, NULL, &signature_len) != 1 || signature_len > 512) goto invalid;
    signature = OPENSSL_malloc(signature_len);
    if (signature == NULL || EVP_DigestSignFinal(context, signature, &signature_len) != 1) goto invalid;
    result = PyBytes_FromStringAndSize((const char *)signature, (Py_ssize_t)signature_len);
    goto cleanup;
invalid:
    PyErr_SetString(PyExc_ValueError, "invalid key, certificate or signing operation");
cleanup:
    OPENSSL_clear_free(signature, signature_len);
    EVP_MD_CTX_free(context);
    EVP_PKEY_free(key);
    X509_free(certificate);
    PKCS8_PRIV_KEY_INFO_free(key_info);
    return result;
}

static PyMethodDef methods[] = {
    {"sign_sha256", sign_sha256, METH_VARARGS, "Sign DER data with a matching RSA private key and certificate."},
    {NULL, NULL, 0, NULL}
};
static struct PyModuleDef module = {PyModuleDef_HEAD_INIT, "skillpack_rsa", NULL, -1, methods};
PyMODINIT_FUNC PyInit_skillpack_rsa(void) { return PyModule_Create(&module); }
