## emit benchmark: colon-dense

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-colon-dense-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-colon-dense-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: colon-dense

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-colon-dense-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-colon-dense-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-colon-dense: MB/s](./ryml-bm-emit-colon-dense-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-colon-dense-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-colon-dense: CPU time](./ryml-bm-emit-colon-dense-cmp-cpu_time_ms.png)](./ryml-bm-emit-colon-dense-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                  emit benchmark: colon-dense                                  |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1449.13 | 194.91x | 19391.50% |          2.14 |       0.01x |     -99.49% |
| ryml.tree         | 1898.18 | 255.31x | 25431.41% |          1.64 |       0.00x |     -99.61% |
| fyaml_str_reserve |   42.31 |   5.69x |   469.14% |         73.42 |       0.18x |     -82.43% |
| fyaml_str         |   42.01 |   5.65x |   465.02% |         73.95 |       0.18x |     -82.30% |
| fyaml_ostream     |   41.81 |   5.62x |   462.40% |         74.30 |       0.18x |     -82.22% |
| yamlcpp_          |    7.43 |   1.00x |     0.00% |        417.86 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

