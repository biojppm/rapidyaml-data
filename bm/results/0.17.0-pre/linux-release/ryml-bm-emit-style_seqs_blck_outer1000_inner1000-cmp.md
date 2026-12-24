## emit benchmark: style_seqs_blck_outer1000_inner1000

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_blck_outer1000_inner1000-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_blck_outer1000_inner1000-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_blck_outer1000_inner1000

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_blck_outer1000_inner1000-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_blck_outer1000_inner1000-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_blck_outer1000_inner1000: MB/s](./ryml-bm-emit-style_seqs_blck_outer1000_inner1000-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_blck_outer1000_inner1000-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_blck_outer1000_inner1000: CPU time](./ryml-bm-emit-style_seqs_blck_outer1000_inner1000-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_blck_outer1000_inner1000-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                     emit benchmark: style_seqs_blck_outer1000_inner1000                      |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  537.18 |  56.34x | 5533.84% |         14.69 |       0.02x |     -98.23% |
| ryml.tree         |  425.20 |  44.59x | 4359.38% |         18.56 |       0.02x |     -97.76% |
| fyaml_str_reserve |   25.77 |   2.70x |  170.27% |        306.17 |       0.37x |     -63.00% |
| fyaml_str         |   26.02 |   2.73x |  172.84% |        303.29 |       0.37x |     -63.35% |
| fyaml_ostream     |   23.92 |   2.51x |  150.87% |        329.85 |       0.40x |     -60.14% |
| yamlcpp_          |    9.53 |   1.00x |    0.00% |        827.49 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

