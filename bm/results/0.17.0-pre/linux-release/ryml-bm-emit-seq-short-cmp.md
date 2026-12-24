## emit benchmark: seq-short

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-short-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-short-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-short

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-short-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-short-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-short: MB/s](./ryml-bm-emit-seq-short-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-seq-short-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-short: CPU time](./ryml-bm-emit-seq-short-cmp-cpu_time_ms.png)](./ryml-bm-emit-seq-short-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                  emit benchmark: seq-short                                   |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  741.67 |  93.38x | 9238.46% |          1.21 |       0.01x |     -98.93% |
| ryml.tree         |  693.53 |  87.32x | 8632.29% |          1.30 |       0.01x |     -98.85% |
| fyaml_str_reserve |   36.30 |   4.57x |  357.05% |         24.77 |       0.22x |     -78.12% |
| fyaml_str         |   36.24 |   4.56x |  356.29% |         24.81 |       0.22x |     -78.08% |
| fyaml_ostream     |   34.39 |   4.33x |  333.02% |         26.14 |       0.23x |     -76.91% |
| yamlcpp_          |    7.94 |   1.00x |    0.00% |        113.20 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

