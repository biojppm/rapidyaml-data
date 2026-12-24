## emit benchmark: style_seqs_blck_outer1000_inner10

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_blck_outer1000_inner10-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_blck_outer1000_inner10-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_blck_outer1000_inner10

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_blck_outer1000_inner10-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_blck_outer1000_inner10-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_blck_outer1000_inner10: MB/s](./ryml-bm-emit-style_seqs_blck_outer1000_inner10-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_blck_outer1000_inner10-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_blck_outer1000_inner10: CPU time](./ryml-bm-emit-style_seqs_blck_outer1000_inner10-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_blck_outer1000_inner10-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                      emit benchmark: style_seqs_blck_outer1000_inner10                       |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  489.58 |  45.54x | 4454.36% |          0.16 |       0.02x |     -97.80% |
| ryml.tree         |  453.50 |  42.19x | 4118.72% |          0.17 |       0.02x |     -97.63% |
| fyaml_str_reserve |   34.52 |   3.21x |  221.15% |          2.29 |       0.31x |     -68.86% |
| fyaml_str         |   34.38 |   3.20x |  219.85% |          2.29 |       0.31x |     -68.74% |
| fyaml_ostream     |   30.94 |   2.88x |  187.81% |          2.55 |       0.35x |     -65.25% |
| yamlcpp_          |   10.75 |   1.00x |    0.00% |          7.34 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

