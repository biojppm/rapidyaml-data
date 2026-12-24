## emit benchmark: dq-crlf-pure

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-crlf-pure-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-crlf-pure-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-crlf-pure

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-crlf-pure-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-crlf-pure-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-crlf-pure: MB/s](./ryml-bm-emit-dq-crlf-pure-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-dq-crlf-pure-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-crlf-pure: CPU time](./ryml-bm-emit-dq-crlf-pure-cmp-cpu_time_ms.png)](./ryml-bm-emit-dq-crlf-pure-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                 emit benchmark: dq-crlf-pure                                 |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  760.87 |   5.19x |  419.43% |          1.62 |       0.19x |     -80.75% |
| ryml.tree         |  782.60 |   5.34x |  434.27% |          1.58 |       0.19x |     -81.28% |
| fyaml_str_reserve |   50.39 |   0.34x |  -65.60% |         24.49 |       2.91x |     190.69% |
| fyaml_str         |   50.24 |   0.34x |  -65.71% |         24.57 |       2.92x |     191.59% |
| fyaml_ostream     |   49.95 |   0.34x |  -65.90% |         24.71 |       2.93x |     193.27% |
| yamlcpp_          |  146.48 |   1.00x |    0.00% |          8.42 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

