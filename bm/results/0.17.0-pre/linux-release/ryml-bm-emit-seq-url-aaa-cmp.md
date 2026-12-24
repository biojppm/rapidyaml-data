## emit benchmark: seq-url-aaa

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-url-aaa-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-url-aaa-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-url-aaa

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-url-aaa-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-url-aaa-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-url-aaa: MB/s](./ryml-bm-emit-seq-url-aaa-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-seq-url-aaa-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-url-aaa: CPU time](./ryml-bm-emit-seq-url-aaa-cmp-cpu_time_ms.png)](./ryml-bm-emit-seq-url-aaa-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                  emit benchmark: seq-url-aaa                                  |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         |  978.28 | 120.21x | 11920.84% |          0.80 |       0.01x |     -99.17% |
| ryml.tree         | 1134.87 | 139.45x | 13844.96% |          0.69 |       0.01x |     -99.28% |
| fyaml_str_reserve |   43.87 |   5.39x |   439.03% |         17.78 |       0.19x |     -81.45% |
| fyaml_str         |   43.82 |   5.38x |   438.47% |         17.80 |       0.19x |     -81.43% |
| fyaml_ostream     |   41.89 |   5.15x |   414.70% |         18.62 |       0.19x |     -80.57% |
| yamlcpp_          |    8.14 |   1.00x |     0.00% |         95.84 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

