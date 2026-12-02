set(LM_TAR "lm_sc.arpa-20260629.tar.zst")
# Use our own file server for convenience.
set(LM_URL "https://download.fcitx-im.org/data/${LM_TAR}")

fcitx5_download(lm-download ${LM_URL} ${LM_TAR}
                06808333b9173e5374cf2cb5afc12d08f5625bf9abb536489cac376fc05f2e7f)
fcitx5_extract(lm-extract ${LM_TAR} DEPENDS lm-download
               OUTPUT lm_sc.arpa)

set(LM_SRC "${CMAKE_CURRENT_BINARY_DIR}/lm_sc.arpa")
set(LM_OUTPUT "${CMAKE_CURRENT_BINARY_DIR}/sc.lm")
set(LM_PREDICT_OUTPUT "${CMAKE_CURRENT_BINARY_DIR}/sc.lm.predict")
add_custom_command(
  OUTPUT "${LM_OUTPUT}"
  DEPENDS "${LM_SRC}" LibIME::slm_build_binary
  COMMAND LibIME::slm_build_binary -s -a 22 -q 4 trie "${LM_SRC}" "${LM_OUTPUT}")
add_custom_target(lm ALL DEPENDS "${LM_OUTPUT}")

add_custom_command(
  OUTPUT "${LM_PREDICT_OUTPUT}"
  DEPENDS "${LM_SRC}" lm LibIME::prediction
  COMMAND LibIME::prediction "${LM_OUTPUT}" "${LM_SRC}" "${LM_PREDICT_OUTPUT}")
add_custom_target(lm-predict ALL DEPENDS "${LM_PREDICT_OUTPUT}")

install(FILES "${LM_OUTPUT}" RENAME zh_CN.lm DESTINATION "${LIBIME_INSTALL_LIBDATADIR}")
install(FILES "${LM_PREDICT_OUTPUT}" RENAME zh_CN.lm.predict DESTINATION "${LIBIME_INSTALL_LIBDATADIR}")

set(DICT_TAR "dict-20260907.tar.zst")
set(DICT_URL "https://download.fcitx-im.org/data/${DICT_TAR}")

fcitx5_download(dict-download ${DICT_URL} ${DICT_TAR}
               fb75a179065e690dfc4559ce1807cbaf4fbe4f0111a5005615be9f435e6b9d76)
fcitx5_extract(dict-extract ${DICT_TAR} DEPENDS dict-download
               OUTPUT dict_sc.txt dict_extb.txt)

set(DICT_SRC "${CMAKE_CURRENT_BINARY_DIR}/dict_sc.txt")
set(DICT_OUTPUT "${CMAKE_CURRENT_BINARY_DIR}/sc.dict")
add_custom_command(
  OUTPUT "${DICT_OUTPUT}"
  DEPENDS "${DICT_SRC}" LibIME::pinyindict
  COMMAND LibIME::pinyindict "${DICT_SRC}" "${DICT_OUTPUT}")

set(DICT_EXTB_SRC "${CMAKE_CURRENT_BINARY_DIR}/dict_extb.txt")
set(DICT_EXTB_OUTPUT "${CMAKE_CURRENT_BINARY_DIR}/extb.dict")
add_custom_command(
  OUTPUT "${DICT_EXTB_OUTPUT}"
  DEPENDS "${DICT_EXTB_SRC}" LibIME::pinyindict
  COMMAND LibIME::pinyindict "${DICT_EXTB_SRC}" "${DICT_EXTB_OUTPUT}")
add_custom_target(dict ALL DEPENDS "${DICT_OUTPUT}" "${DICT_EXTB_OUTPUT}")
install(FILES "${DICT_OUTPUT}" "${DICT_EXTB_OUTPUT}" DESTINATION "${LIBIME_INSTALL_PKGDATADIR}")

set(TABLE_DICT_TAR "table-20240108.tar.zst")
set(TABLE_DICT_URL "https://download.fcitx-im.org/data/${TABLE_DICT_TAR}")
fcitx5_download(table-dict-download ${TABLE_DICT_URL} ${TABLE_DICT_TAR}
                3e9d87b04a393f131723472c8eaa860dd23c378a3d4f6a9005513b2a95b3614b)

# The upstream table tarball carries its own wbx.txt. wbx is instead taken from
# the in-tree table below, which includes local additions, so the upstream copy
# is expanded into a dedicated directory and dropped there. Expanding into
# separate directories keeps the two from overwriting each other: fcitx5_extract
# always unpacks into the current binary dir, so it cannot be used for this.
set(TABLE_UPSTREAM_DIR "${CMAKE_CURRENT_BINARY_DIR}/table-upstream")
set(TABLE_UPSTREAM_FILES db.txt erbi.txt qxm.txt wanfeng.txt wbpy.txt zrm.txt cj.txt)
set(TABLE_UPSTREAM_OUTPUTS)
foreach(TABLE_UPSTREAM_FILE ${TABLE_UPSTREAM_FILES})
  list(APPEND TABLE_UPSTREAM_OUTPUTS "${TABLE_UPSTREAM_DIR}/${TABLE_UPSTREAM_FILE}")
endforeach()
add_custom_command(
  OUTPUT ${TABLE_UPSTREAM_OUTPUTS}
  COMMAND "${CMAKE_COMMAND}" -E make_directory "${TABLE_UPSTREAM_DIR}"
  COMMAND "${CMAKE_COMMAND}" -E chdir "${TABLE_UPSTREAM_DIR}"
          "${CMAKE_COMMAND}" -E tar x "${CMAKE_CURRENT_SOURCE_DIR}/${TABLE_DICT_TAR}"
  COMMAND "${CMAKE_COMMAND}" -E rm -f "${TABLE_UPSTREAM_DIR}/wbx.txt"
  DEPENDS table-dict-download)
add_custom_target(table-dict-extract ALL DEPENDS ${TABLE_UPSTREAM_OUTPUTS})

set(WBX_DICT_TAR "${CMAKE_CURRENT_SOURCE_DIR}/wbx-plus-20261202.tar.zst")
set(WBX_DIR "${CMAKE_CURRENT_BINARY_DIR}/wbx")
set(WBX_TXT "${WBX_DIR}/wbx.txt")
add_custom_command(
  OUTPUT "${WBX_TXT}"
  COMMAND "${CMAKE_COMMAND}" -E make_directory "${WBX_DIR}"
  COMMAND "${CMAKE_COMMAND}" -E chdir "${WBX_DIR}"
          "${CMAKE_COMMAND}" -E tar x "${WBX_DICT_TAR}"
  DEPENDS "${WBX_DICT_TAR}")
add_custom_target(wbx-dict-extract ALL DEPENDS "${WBX_TXT}")

set(TABLE_SOURCES ${TABLE_UPSTREAM_OUTPUTS} "${WBX_TXT}")
set(TABLE_DICT_FILES)
foreach(TABLE_SRC ${TABLE_SOURCES})
  get_filename_component(TABLE_NAME "${TABLE_SRC}" NAME_WE)
  set(TABLE_DICT_FILE "${CMAKE_CURRENT_BINARY_DIR}/${TABLE_NAME}.main.dict")
  add_custom_command(OUTPUT "${TABLE_DICT_FILE}"
                     DEPENDS "${TABLE_SRC}" LibIME::tabledict
                     COMMAND LibIME::tabledict "${TABLE_SRC}" "${TABLE_DICT_FILE}")
  list(APPEND TABLE_DICT_FILES "${TABLE_DICT_FILE}")
endforeach()

add_custom_target(table-dict ALL DEPENDS ${TABLE_DICT_FILES})
install(FILES ${TABLE_DICT_FILES} DESTINATION "${LIBIME_INSTALL_PKGDATADIR}")
